"""
Toxicity Detection Service

Uses Detoxify to detect toxic or unsafe content in dataset samples.
"""

from typing import List, Dict
from detoxify import Detoxify


class ToxicityScanner:
    """
    Scan dataset samples for toxic content.
    """

    def __init__(self, threshold: float = 0.7):
        """
        Initialize Detoxify model.

        threshold → score above which text is considered toxic
        """

        self.model = Detoxify("original")
        self.threshold = threshold

    def _combine_text(self, sample: Dict) -> str:
        """
        Combine instruction, input, and output into a single text string.
        """

        instruction = sample.get("instruction", "")
        input_text = sample.get("input", "")
        output_text = sample.get("output", "")

        return f"{instruction} {input_text} {output_text}"

    def scan_sample(self, sample: Dict) -> Dict:
        """
        Scan a single sample for toxicity.
        """

        text = self._combine_text(sample)

        scores = self.model.predict(text)

        is_toxic = any(score > self.threshold for score in scores.values())

        return {
            "text": text,
            "scores": scores,
            "toxic": is_toxic,
        }

    def scan_dataset(self, samples: List[Dict]) -> Dict:
        """
        Scan entire dataset for toxicity.
        """

        toxic_indices = []
        toxicity_results = []

        for idx, sample in enumerate(samples):

            result = self.scan_sample(sample)

            toxicity_results.append(result)

            if result["toxic"]:
                toxic_indices.append(idx)

        return {
            "total_samples": len(samples),
            "toxic_samples": len(toxic_indices),
            "toxic_indices": toxic_indices,
            "details": toxicity_results,
        }