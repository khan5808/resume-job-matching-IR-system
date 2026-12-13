# Information Retrieval Project - BM25 Class

# Imports
import math
from collections import Counter

class BM25:
    """
    Same class functionality in Resume_Job_Matching_NB notebook.
    Reproduced in Python file to be used for Streamlit.
    """

    # Constructor
    def __init__(self, documents, k1=1.5, b=0.75):
        if not documents:
            raise ValueError("BM25 Requires at Least 1 Document.")
        if k1 <= 0:
            raise ValueError("K1 Value Must Be Greater Than 0.")
        if not 0 <= b <= 1:
            raise ValueError("B Value Must Be Between 0 and 1.")

        self.documents = [list(tokens) for tokens in documents]
        self.k1 = k1
        self.b = b
        self.document_lengths = [len(tokens) for tokens in self.documents]
        self.average_length = sum(self.document_lengths) / len(self.document_lengths) or 1.0
        self.term_frequencies = [Counter(tokens) for tokens in self.documents]

        document_freq = Counter()
        for freq in self.term_frequencies:
            document_freq.update(freq.keys())

        doc_count = len(self.documents)
        self.inverse_doc_freq = {
            term: math.log1p(
                (doc_count - freq + 0.5) / (freq + 0.5)
            )
            for term, freq in document_freq.items()
        }

    # Score Function
    def score(self, query_tokens, doc_index):
        query_freq = Counter(query_tokens)
        term_freq = self.term_frequencies[doc_index]
        doc_length = self.document_lengths[doc_index]
        score = 0.0

        for term, query_count in query_freq.items():
            freq = term_freq.get(term, 0)
            if freq == 0:
                continue

            length_normalizer = 1 - self.b + self.b * doc_length / self.average_length
            term_score = (
                self.inverse_doc_freq[term]
                * freq * (self.k1 + 1)
                / (freq + self.k1 * length_normalizer)
            )
            query_weight = query_count * 9 / (query_count + 8)
            score += term_score * query_weight

        return score

    # Ranking Function
    def rank(self, query_tokens, top_k=10):
        if top_k < 0:
            raise ValueError("top_k cannot be negative.")
        if top_k == 0 or not query_tokens:
            return []

        scored = [
            (index, self.score(query_tokens, index))
            for index in range(len(self.documents))
        ]
        scored = [(index, score) for index, score in scored if score > 0]
        scored.sort(key=lambda result: (-result[1], result[0]))
        return scored[:top_k]
