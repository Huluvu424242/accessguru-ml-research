"""Training-only fit for named numeric or categorical features."""

import math
from collections.abc import Mapping, Sequence

from scipy.sparse import csr_matrix
from sklearn.feature_extraction import DictVectorizer
from sklearn.preprocessing import OneHotEncoder


class NamedEncoder:
    """Explicit numeric binary/count, one-hot categorical or mixed dictionary encoding."""

    def __init__(self, mode: str):
        if mode not in {'binary', 'count', 'one_hot', 'dict'}:
            raise ValueError('Unknown encoder mode')
        self.mode = mode
        self._encoder = None
        self._fields: tuple[str, ...]

    def _prepare(self, records: Sequence[Mapping]):
        if any(not isinstance(name, str) or not name or '=' in name
               for row in records for name in row):
            raise ValueError('Feature names must be nonempty strings without equals signs')
        if self.mode == 'one_hot':
            return [[row[field] for field in self._fields] for row in records]
        if self.mode in {'binary', 'count'}:
            result = []
            for row in records:
                current = {}
                for name, value in row.items():
                    if (type(value) not in {int, float, bool} or not math.isfinite(value)
                            or value < 0):
                        raise ValueError('Binary and count modes require nonnegative numbers')
                    current[name] = int(value != 0) if self.mode == 'binary' else value
                result.append(current)
            return result
        return list(records)

    def fit(self, records: Sequence[Mapping], *, partition: str):
        """Fit once on explicitly marked training data; no implicit transform or test fitting."""
        if partition != 'train':
            raise ValueError('Fit requires training partition')
        if self._encoder is not None:
            raise ValueError('Encoder is already fitted; create a new encoder for another fold')
        if not records or not any(records):
            raise ValueError('Training records must contain at least one feature')
        if self.mode == 'one_hot':
            if not records[0]:
                raise ValueError('One-hot training records must have categorical fields')
            self._fields = tuple(sorted(records[0]))
            if any(set(row) != set(self._fields) or any(type(v) is not str for v in row.values())
                   for row in records):
                raise ValueError('One-hot records require identical string fields')
            encoder = OneHotEncoder(handle_unknown='ignore', sparse_output=True)
        else:
            encoder = DictVectorizer(sparse=True, sort=True)
        encoder.fit(self._prepare(records))
        names = (encoder.get_feature_names_out(self._fields) if self.mode == 'one_hot'
                 else encoder.get_feature_names_out())
        if len(set(names)) != len(names):
            raise ValueError('Encoded feature names must be unique')
        self._encoder = encoder
        return self

    def transform(self, records: Sequence[Mapping]):
        """Apply existing fitted schema; unknown dictionary keys/categories are ignored."""
        if self._encoder is None:
            raise ValueError('Encoder has not been fitted')
        if not records:
            return csr_matrix((0, len(self.feature_names())))
        if self.mode == 'one_hot' and any(
            set(row) != set(self._fields) or any(type(v) is not str for v in row.values())
            for row in records
        ):
            raise ValueError('One-hot records require identical string fields')
        return self._encoder.transform(self._prepare(records)).tocsr()

    def feature_names(self) -> tuple[str, ...]:
        if self._encoder is None:
            raise ValueError('Encoder has not been fitted')
        if self.mode == 'one_hot':
            return tuple(self._encoder.get_feature_names_out(self._fields))
        return tuple(self._encoder.get_feature_names_out())
