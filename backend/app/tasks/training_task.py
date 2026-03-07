from app.core.celery_app import celery_app
from app.core.database import SessionLocal

from app.crud.job_crud import update_job_status, get_job
from app.crud.dataset_crud import get_dataset
from app.crud.model_registry_crud import create_model

from app.training.dataset_loader import DatasetLoader
from app.training.model_loader import ModelLoader
from app.training.trainer import LLMTrainer
from app.training.evaluator import ModelEvaluator
from app.training.artifact_manager import ArtifactManager

from app.services.wandb_service import WandBService


@celery_app.task
def run_training_job(job_id: int):
    """
    Celery task to run the full training pipeline.
    """

    db = SessionLocal()

    wandb_service = WandBService()

    try:
        # -------------------------
        # Get Job + Dataset
        # -------------------------
        job = get_job(db, job_id)
        dataset = get_dataset(db, job.dataset_id)

        update_job_status(db, job_id, "running")

        # -------------------------
        # Start W&B run
        # -------------------------
        wandb_service.start_run(
            job_id=job_id,
            dataset_id=dataset.id,
            config={
                "dataset_name": dataset.name,
                "learning_rate": 2e-4,
                "epochs": 1,
            },
        )

        # -------------------------
        # Load Dataset
        # -------------------------
        dataset_loader = DatasetLoader()
        train_dataset = dataset_loader.build_dataset(dataset.file_path)

        # -------------------------
        # Load Model
        # -------------------------
        model_loader = ModelLoader()
        model, tokenizer = model_loader.load_model_and_tokenizer()

        # -------------------------
        # Trainer
        # -------------------------
        trainer = LLMTrainer(
            model=model,
            tokenizer=tokenizer,
            dataset=train_dataset,
        )

        trainer.train()

        # -------------------------
        # Evaluate Model
        # -------------------------
        evaluator = ModelEvaluator()
        metrics = evaluator.evaluate(trainer.model)

        # -------------------------
        # Log Metrics to W&B
        # -------------------------
        wandb_service.log_metrics(metrics)

        # -------------------------
        # Save Artifacts
        # -------------------------
        artifact_manager = ArtifactManager()

        artifact_dir = artifact_manager.save_model(trainer.model)

        artifact_manager.save_metrics(metrics, artifact_dir)

        # -------------------------
        # Register Model in Registry
        # -------------------------
        create_model(
            db=db,
            job_id=job_id,
            dataset_id=dataset.id,
            base_model="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
            artifact_path=artifact_dir,
            metrics=metrics,
            hyperparameters={
                "learning_rate": 2e-4,
                "epochs": 1,
            },
        )

        # -------------------------
        # Finish W&B run
        # -------------------------
        wandb_service.finish_run()

        update_job_status(db, job_id, "completed")

    except Exception as e:

        update_job_status(db, job_id, "failed", str(e))

        wandb_service.finish_run()

        raise e

    finally:
        db.close()