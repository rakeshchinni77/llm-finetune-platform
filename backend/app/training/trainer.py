from transformers import Trainer, TrainingArguments
import os


class LLMTrainer:
    """
    Handles LLM training using HuggingFace Trainer.
    """

    def __init__(
        self,
        model,
        tokenizer,
        dataset,
        output_dir: str = "training_output",
    ):
        self.model = model
        self.tokenizer = tokenizer
        self.dataset = dataset
        self.output_dir = output_dir

        # tokenize dataset immediately
        self.dataset = self.tokenize_dataset(self.dataset)

    def tokenize_function(self, examples):
        """
        Convert text into model tokens.
        """

        tokens = self.tokenizer(
            examples["text"],
            padding="max_length",
            truncation=True,
            max_length=256,
        )

        # For causal LM training labels = input_ids
        tokens["labels"] = tokens["input_ids"].copy()

        return tokens

    def tokenize_dataset(self, dataset):
        """
        Apply tokenization to the dataset.
        """

        tokenized = dataset.map(
            self.tokenize_function,
            batched=True,
            remove_columns=["text"],
        )

        return tokenized

    def create_training_args(self):
        """
        Define training configuration.
        """

        training_args = TrainingArguments(
            output_dir=self.output_dir,

            # training parameters
            per_device_train_batch_size=2,
            gradient_accumulation_steps=2,
            learning_rate=2e-4,
            num_train_epochs=1,

            # logging
            logging_steps=10,
            save_strategy="epoch",

            # hardware
            fp16=False,

            # W&B integration
            report_to="wandb",

            disable_tqdm=False,
        )

        return training_args

    def create_trainer(self):
        """
        Build HuggingFace Trainer.
        """

        args = self.create_training_args()

        trainer = Trainer(
            model=self.model,
            args=args,
            train_dataset=self.dataset,
            tokenizer=self.tokenizer,
        )

        return trainer

    def train(self):
        """
        Run the training process.
        """

        os.makedirs(self.output_dir, exist_ok=True)

        trainer = self.create_trainer()

        trainer.train()

        return trainer