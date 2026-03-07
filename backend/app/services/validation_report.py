"""
Validation Report Generator

Creates a validation_report.json summarizing dataset quality checks
and uploads the report to MinIO.
"""

import json
import uuid
from datetime import datetime
from typing import Dict

from app.services.s3_service import S3Service


class ValidationReportGenerator:
    """
    Generate and store dataset validation reports.
    """

    def __init__(self):
        self.s3 = S3Service()

    def build_report(
        self,
        dataset_id: int,
        user_id: int,
        total_rows: int,
        token_stats: Dict,
        duplicate_indices: list,
        toxicity_results: Dict,
    ) -> Dict:
        """
        Build validation report structure.
        """

        report = {
            "dataset_id": dataset_id,
            "user_id": user_id,
            "generated_at": datetime.utcnow().isoformat(),
            "summary": {
                "total_rows": total_rows,
                "duplicate_rows": len(duplicate_indices),
                "toxic_rows": toxicity_results.get("toxic_samples", 0),
                "total_tokens": token_stats.get("total_tokens", 0),
                "avg_tokens": token_stats.get("avg_tokens", 0),
                "max_tokens": token_stats.get("max_tokens", 0),
            },
            "details": {
                "duplicate_indices": duplicate_indices,
                "toxicity_indices": toxicity_results.get("toxic_indices", []),
            },
        }

        return report

    def upload_report(
        self,
        user_id: int,
        report: Dict,
    ) -> str:
        """
        Upload validation report to MinIO.
        """

        report_json = json.dumps(report, indent=2)

        object_key = (
            f"datasets/user_{user_id}/reports/"
            f"{uuid.uuid4().hex}_validation_report.json"
        )

        self.s3.upload_bytes(
            data=report_json.encode("utf-8"),
            object_key=object_key,
            content_type="application/json",
        )

        return object_key

    def generate_and_store(
        self,
        dataset_id: int,
        user_id: int,
        total_rows: int,
        token_stats: Dict,
        duplicate_indices: list,
        toxicity_results: Dict,
    ) -> str:
        """
        Generate validation report and upload it to MinIO.
        """

        report = self.build_report(
            dataset_id=dataset_id,
            user_id=user_id,
            total_rows=total_rows,
            token_stats=token_stats,
            duplicate_indices=duplicate_indices,
            toxicity_results=toxicity_results,
        )

        report_path = self.upload_report(
            user_id=user_id,
            report=report,
        )

        return report_path