"""
Duplicate Detection Service

Uses MinHash + LSH from datasketch to detect near-duplicate samples
in LLM training datasets.
"""

from typing import List, Tuple
from datasketch import MinHash, MinHashLSH


class DuplicateDetector:
    """
    Detect near-duplicate samples using MinHash.
    """

    def __init__(
        self,
        num_perm: int = 128,
        threshold: float = 0.9,
    ):
        """
        Initialize MinHashLSH index.

        num_perm: number of permutations (accuracy vs speed)
        threshold: similarity threshold for duplicate detection
        """

        self.num_perm = num_perm
        self.threshold = threshold

        self.lsh = MinHashLSH(
            threshold=self.threshold,
            num_perm=self.num_perm,
        )

    def _create_minhash(self, text: str) -> MinHash:
        """
        Convert text into MinHash signature.
        """

        m = MinHash(num_perm=self.num_perm)

        # tokenize by words
        for token in text.lower().split():
            m.update(token.encode("utf8"))

        return m

    def find_duplicates(
        self,
        samples: List[dict],
    ) -> Tuple[List[int], List[Tuple[int, int]]]:
        """
        Detect duplicate samples.

        Returns:
        duplicate_indices → list of sample indices that are duplicates
        duplicate_pairs → list of matching index pairs
        """

        minhashes = []
        duplicate_indices = set()
        duplicate_pairs = []

        for idx, sample in enumerate(samples):

            text = (
                sample.get("instruction", "")
                + " "
                + sample.get("input", "")
                + " "
                + sample.get("output", "")
            )

            m = self._create_minhash(text)

            matches = self.lsh.query(m)

            if matches:
                duplicate_indices.add(idx)

                for match in matches:
                    duplicate_pairs.append((match, idx))

            self.lsh.insert(str(idx), m)
            minhashes.append(m)

        return list(duplicate_indices), duplicate_pairs