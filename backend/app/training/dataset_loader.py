import json
import tempfile

from datasets import Dataset

from app.services.s3_service import S3Service
from app.core.config import settings


class DatasetLoader:

    def __init__(self):
        self.s3 = S3Service()

    def download_from_s3(self, object_key):
        """
        Download dataset from MinIO to a temporary local file.
        """

        tmp_file = tempfile.NamedTemporaryFile(delete=False)

        self.s3.client.download_fileobj(
            Bucket=settings.S3_BUCKET,
            Key=object_key,
            Fileobj=tmp_file
        )

        tmp_file.close()

        return tmp_file.name

    def load_jsonl(self, file_path):
        """
        Load JSONL dataset from file.
        """

        samples = []

        with open(file_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()

                if not line:
                    continue

                samples.append(json.loads(line))

        return samples

    def format_instruction(self, sample):
        """
        Convert dataset row to instruction format.
        """

        instruction = sample.get("instruction", "")
        input_text = sample.get("input", "")
        output_text = sample.get("output", "")

        text = f"""### Instruction:
{instruction}

### Input:
{input_text}

### Response:
{output_text}
"""

        return {"text": text}

    def build_dataset(self, object_key):
        """
        Build HuggingFace dataset for training.
        """

        # Step 1 — download dataset from MinIO
        local_file = self.download_from_s3(object_key)

        # Step 2 — load JSONL
        samples = self.load_jsonl(local_file)

        # Step 3 — format dataset
        formatted = [self.format_instruction(s) for s in samples]

        dataset = Dataset.from_list(formatted)

        return dataset