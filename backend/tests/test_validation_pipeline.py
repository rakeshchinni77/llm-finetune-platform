import io
import pytest
from app.services.validation import DatasetValidator


def test_jsonl_parsing():
    """
    Test that JSONL dataset is parsed correctly.
    """

    dataset_content = """{"instruction":"Say hello","input":"","output":"Hello"}
{"instruction":"Say bye","input":"","output":"Goodbye"}
"""

    validator = DatasetValidator()

    file_obj = io.BytesIO(dataset_content.encode("utf-8"))

    result = validator.validate_dataset(
        file_obj=file_obj,
        dataset_id=1,
        user_id=1
    )

    assert result["total_rows"] == 2
    assert "report_path" in result


def test_invalid_structure():
    """
    Test dataset validation when required fields are missing.
    Expect ValueError.
    """

    dataset_content = """{"instruction":"Hello only"}
{"instruction":"Another row"}
"""

    validator = DatasetValidator()

    file_obj = io.BytesIO(dataset_content.encode("utf-8"))

    with pytest.raises(ValueError):
        validator.validate_dataset(
            file_obj=file_obj,
            dataset_id=2,
            user_id=1
        )


def test_instruction_format():
    """
    Ensure instruction fields exist in dataset samples.
    """

    dataset_content = """{"instruction":"Explain AI","input":"","output":"Artificial Intelligence"}
"""

    validator = DatasetValidator()

    file_obj = io.BytesIO(dataset_content.encode("utf-8"))

    result = validator.validate_dataset(
        file_obj=file_obj,
        dataset_id=3,
        user_id=1
    )

    assert result["total_rows"] == 1