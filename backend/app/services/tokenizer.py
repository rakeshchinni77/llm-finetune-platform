import tiktoken


class TokenCounter:
    """
    Token counting service using tiktoken.
    """

    def __init__(self, model: str = "gpt-3.5-turbo"):
        self.encoding = tiktoken.encoding_for_model(model)

    def count_tokens(self, text: str) -> int:
        """
        Count tokens for a single text string.
        """
        tokens = self.encoding.encode(text)
        return len(tokens)

    def analyze_dataset(self, samples):
        """
        Analyze token statistics for dataset.
        """

        token_counts = []

        for sample in samples:

            text = (
                sample.get("instruction", "")
                + " "
                + sample.get("input", "")
                + " "
                + sample.get("output", "")
            )

            tokens = self.count_tokens(text)

            token_counts.append(tokens)

        total_tokens = sum(token_counts)

        avg_tokens = total_tokens / len(token_counts)

        max_tokens = max(token_counts)

        return {
            "total_tokens": total_tokens,
            "avg_tokens": round(avg_tokens, 2),
            "max_tokens": max_tokens,
        }