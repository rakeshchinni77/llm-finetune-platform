from unittest.mock import patch, MagicMock
from app.services.wandb_service import WandBService


@patch("app.services.wandb_service.wandb")
def test_start_run(mock_wandb):
    """
    Test starting a W&B run.
    """

    mock_run = MagicMock()
    mock_wandb.init.return_value = mock_run

    service = WandBService()

    service.start_run(
        job_id=1,
        dataset_id=10,
        config={"lr": 0.001}
    )

    mock_wandb.init.assert_called_once()

    # ensure run stored
    assert service.run == mock_run


@patch("app.services.wandb_service.wandb")
def test_log_metrics(mock_wandb):
    """
    Test logging metrics when run exists.
    """

    mock_run = MagicMock()
    mock_wandb.init.return_value = mock_run

    service = WandBService()

    service.start_run(
        job_id=1,
        dataset_id=10,
        config={}
    )

    metrics = {"loss": 0.2}

    service.log_metrics(metrics, step=1)

    mock_wandb.log.assert_called_with(metrics, step=1)


@patch("app.services.wandb_service.wandb")
def test_finish_run(mock_wandb):
    """
    Test finishing a W&B run.
    """

    mock_run = MagicMock()
    mock_wandb.init.return_value = mock_run

    service = WandBService()

    service.start_run(
        job_id=1,
        dataset_id=10,
        config={}
    )

    service.finish_run()

    mock_wandb.finish.assert_called_once()

    assert service.run is None