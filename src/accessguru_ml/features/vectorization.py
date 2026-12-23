"""Training-only n-gram and TF-IDF vectorization for token sequences and text fields."""

from collections.abc import Mapping, Sequence

from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer

from accessguru_ml.features.text import tokenize


def _identity(document):
    return document


class TextVectorizer:
    """Explicit input type and vocabulary settings; no implicit training on test data."""

    def __init__(self, *, mode: str, input_kind: str, ngram_range: tuple[int, int],
                 min_df: int | float, max_df: int | float, max_features: int | None,
                 vocabulary: Mapping[str, int] | None):
        if input_kind not in {'tokens', 'text'}:
            raise ValueError('Input kind must be tokens or text')
        if mode not in {'count', 'tfidf'}:
            raise ValueError('Mode must be count or tfidf')
        self.input_kind = input_kind
        cls = CountVectorizer if mode == 'count' else TfidfVectorizer
        self._encoder = cls(tokenizer=_identity,
                            lowercase=False, token_pattern=None, ngram_range=ngram_range,
                            min_df=min_df, max_df=max_df, max_features=max_features,
                            vocabulary=vocabulary)
        self._fitted = False

    def _prepare(self, records: Sequence):
        result = []
        for record in records:
            if self.input_kind == 'text':
                if not isinstance(record, str):
                    raise ValueError('Text vectorizer requires string records')
                result.append(list(tokenize(record)))
            else:
                if (not isinstance(record, (tuple, list))
                        or any(not isinstance(x, str) for x in record)):
                    raise ValueError('Token vectorizer requires sequences of strings')
                if any(not x or any(char.isspace() for char in x) for x in record):
                    raise ValueError('Tokens must be nonempty and contain no whitespace')
                result.append(list(record))
        return result

    def fit(self, records: Sequence, *, partition: str):
        if partition != 'train':
            raise ValueError('Fit requires training partition')
        if self._fitted:
            raise ValueError('Vectorizer already fitted; create a new instance for another fold')
        if len(records) == 0:
            raise ValueError('Training records must not be empty')
        self._encoder.fit(self._prepare(records))
        self._fitted = True
        return self

    def transform(self, records: Sequence):
        if not self._fitted:
            raise ValueError('Vectorizer has not been fitted')
        if len(records) == 0:
            return self._encoder.transform([[]])[:0].tocsr()
        return self._encoder.transform(self._prepare(records)).tocsr()

    def feature_names(self) -> tuple[str, ...]:
        if not self._fitted:
            raise ValueError('Vectorizer has not been fitted')
        return tuple(self._encoder.get_feature_names_out())
