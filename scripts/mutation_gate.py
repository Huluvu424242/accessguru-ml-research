"""Run fresh technical mutation tests and evaluate the owner-reviewed threshold."""

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from decimal import ROUND_DOWN, Decimal
from importlib.metadata import version
from pathlib import Path

STATUS = {0: 'survived', 1: 'killed', 5: 'no_tests', 33: 'no_tests', 36: 'timeout',
          -24: 'timeout', 24: 'timeout', 152: 'timeout', 255: 'timeout'}


def assess(codes: list[int | None]) -> tuple[Decimal, dict[str, int]]:
    """Count every mutant; reject incomplete or technical-error runs."""
    if not codes or any(type(code) is not int or code not in STATUS for code in codes):
        raise ValueError('Empty, incomplete or technically invalid mutation run')
    counts = Counter(STATUS[code] for code in codes)
    score = (Decimal(counts['killed']) * 100 / len(codes)).quantize(
        Decimal('0.01'), rounding=ROUND_DOWN
    )
    return score, dict(counts)


def validate_threshold(score: Decimal, proposed: Decimal, accepted: Decimal) -> None:
    if not (Decimal(1) <= accepted <= proposed <= Decimal(100)):
        raise ValueError('Threshold outside range or lower than accepted value')
    if score < proposed:
        raise ValueError('Mutation score below proposed threshold')


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--accepted', required=True, type=Decimal)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    proposed = Decimal((root / 'configs/mutation-threshold.txt').read_text().strip())
    subprocess.run([sys.executable, '-m', 'pytest', 'tests/unit'], cwd=root, check=True)
    with tempfile.TemporaryDirectory(prefix='accessguru-mutation-') as name:
        work = Path(name)
        for path in ['src/accessguru_ml', 'tests/unit', 'tests/fixtures']:
            shutil.copytree(root / path, work / path,
                            ignore=shutil.ignore_patterns('*.ipynb', '__pycache__'))
        shutil.copy2(root / 'pyproject.toml', work)
        subprocess.run([sys.executable, '-m', 'mutmut', 'run', '--max-children', '2'],
                       cwd=work, check=True)
        source = work / 'src/accessguru_ml'
        codes = []
        for path in sorted(source.rglob('*.py')):
            meta = work / 'mutants' / (str(path.relative_to(work)) + '.meta')
            with meta.open(encoding='utf-8') as file:
                codes.extend(json.load(file)['exit_code_by_key'].values())
        score, counts = assess(codes)
        print(json.dumps({'mutmut_version': version('mutmut'), 'scope': 'src/accessguru_ml',
                          'total': len(codes), 'counts': counts, 'score_percent': str(score),
                          'accepted_percent': str(args.accepted),
                          'proposed_percent': str(proposed)}, sort_keys=True))
        validate_threshold(score, proposed, args.accepted)
        if score > proposed:
            print(f'Owner review: propose {score}% after successful complete run.')


if __name__ == '__main__':
    main()
