import json
from typing import List, Dict, Any

from app.services.tokenizer import TokenCounter
from app.services.duplicate_detector import DuplicateDetector
from app.services.toxicity_scan import ToxicityScanner
from app.services.validation_report import ValidationReportGenerator


class DatasetValidator:
    """
    Full dataset validation pipeline.
    """

    def __init__(self):

        self.token_counter = TokenCounter()
        self.duplicate_detector = DuplicateDetector()
        self.toxicity_scanner = ToxicityScanner()
        self.report_generator = ValidationReportGenerator()

    # ---------------------------
    # JSON Validation
    # ---------------------------

    def load_jsonl(self, file_obj) -> List[Dict[str, Any]]:
        """
        Load JSONL dataset and validate structure.
        """

        samples = []

        for line_number, line in enumerate(file_obj, start=1):

            try:
                data = json.loads(line)

            except json.JSONDecodeError:
                raise ValueError(f"Invalid JSON at line {line_number}")

            if not all(k in data for k in ["instruction", "input", "output"]):
                raise ValueError(
                    f"Missing required fields at line {line_number}"
                )

            samples.append(data)

        return samples

    # ---------------------------
    # Full Validation Pipeline
    # ---------------------------

    def validate_dataset(
        self,
        file_obj,
        dataset_id: int,
        user_id: int,
    ) -> Dict[str, Any]:
        """
        Run full dataset validation pipeline.
        """

        # Step 1 — Load JSONL
        samples = self.load_jsonl(file_obj)

        total_rows = len(samples)

        if total_rows == 0:
            raise ValueError("Dataset is empty")

        # Step 2 — Token Counting
        token_stats = self.token_counter.analyze_dataset(samples)

        # Step 3 — Duplicate Detection
        duplicate_indices = self.duplicate_detector.find_duplicates(samples)

        # Step 4 — Toxicity Detection
        toxicity_results = self.toxicity_scanner.scan_dataset(samples)

        # Step 5 — Generate Validation Report
        report_path = self.report_generator.generate_and_store(
            dataset_id=dataset_id,
            user_id=user_id,
            total_rows=total_rows,
            token_stats=token_stats,
            duplicate_indices=duplicate_indices,
            toxicity_results=toxicity_results,
        )

        return {
            "total_rows": total_rows,
            "token_stats": token_stats,
            "duplicate_count": len(duplicate_indices),
            "toxic_samples": toxicity_results["toxic_samples"],
            "report_path": report_path,
        }