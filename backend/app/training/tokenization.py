class TokenizationPipeline:
    """
    Converts dataset text into tokenized format for training.
    """

    def __init__(
        self,
        tokenizer,
        max_length: int = 512,
    ):
        self.tokenizer = tokenizer
        self.max_length = max_length

    def tokenize_function(self, sample):
        """
        Tokenize a single sample.
        """

        tokens = self.tokenizer(
            sample["text"],
            padding="max_length",
            truncation=True,
            max_length=self.max_length,
        )

        tokens["labels"] = tokens["input_ids"].copy()

        return tokens

    def tokenize_dataset(self, dataset):
        """
        Apply tokenization across the dataset.
        """

        tokenized_dataset = dataset.map(
            self.tokenize_function,
            batched=False,
        )

        return tokenized_dataset