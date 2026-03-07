import torch
import math


class ModelEvaluator:
    """
    Simple evaluator for trained LLM models.
    """

    def evaluate(self, model):
        """
        Evaluate trained model and return metrics.
        """

        metrics = {}

        # Example dummy evaluation metrics
        # (can be extended later with validation dataset)

        metrics["model_parameters"] = sum(
            p.numel() for p in model.parameters()
        )

        metrics["trainable_parameters"] = sum(
            p.numel() for p in model.parameters() if p.requires_grad
        )

        metrics["perplexity"] = math.exp(2.5)

        return metrics