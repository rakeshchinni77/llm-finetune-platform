import wandb


class WandBService:
    """
    Wrapper for Weights & Biases experiment tracking.
    """

    def __init__(
        self,
        project_name: str = "llm-finetune-platform",
    ):
        self.project_name = project_name
        self.run = None

    def start_run(
        self,
        job_id: int,
        dataset_id: int,
        config: dict = None,
    ):
        """
        Start a new W&B experiment.
        """

        run_name = f"training-job-{job_id}"

        self.run = wandb.init(
            project=self.project_name,
            name=run_name,
            config=config or {},
            reinit=True,
        )

        wandb.config.update(
            {
                "job_id": job_id,
                "dataset_id": dataset_id,
            }
        )

    def log_metrics(self, metrics: dict, step: int = None):
        """
        Log metrics to W&B.
        """

        if self.run:
            wandb.log(metrics, step=step)

    def finish_run(self):
        """
        Finish the experiment.
        """

        if self.run:
            wandb.finish()
            self.run = None