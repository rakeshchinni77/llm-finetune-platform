import os
import json
from datetime import datetime


class ArtifactManager:
    """
    Handles saving trained models and metrics.
    """

    def __init__(self, base_dir: str = "artifacts"):
        self.base_dir = base_dir

        os.makedirs(self.base_dir, exist_ok=True)

    def create_run_dir(self):
        """
        Create unique artifact directory.
        """

        timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")

        run_dir = os.path.join(self.base_dir, f"run_{timestamp}")

        os.makedirs(run_dir, exist_ok=True)

        return run_dir

    def save_model(self, model):
        """
        Save trained model to artifact directory.
        """

        run_dir = self.create_run_dir()

        model_dir = os.path.join(run_dir, "model")

        os.makedirs(model_dir, exist_ok=True)

        model.save_pretrained(model_dir)

        return run_dir

    def save_metrics(self, metrics: dict, artifact_dir: str):
        """
        Save training metrics.
        """

        metrics_path = os.path.join(artifact_dir, "metrics.json")

        with open(metrics_path, "w") as f:
            json.dump(metrics, f, indent=2)

        return metrics_path