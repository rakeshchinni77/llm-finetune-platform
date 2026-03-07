from peft import LoraConfig, get_peft_model, TaskType


class LoRAConfigurator:
    """
    Applies LoRA adapters to a base model.
    """

    def __init__(
        self,
        r: int = 16,
        alpha: int = 32,
        dropout: float = 0.05,
    ):
        self.r = r
        self.alpha = alpha
        self.dropout = dropout

    def create_lora_config(self):
        """
        Create LoRA configuration.
        """

        config = LoraConfig(
            r=self.r,
            lora_alpha=self.alpha,
            target_modules=[
                "q_proj",
                "v_proj",
            ],
            lora_dropout=self.dropout,
            bias="none",
            task_type=TaskType.CAUSAL_LM,
        )

        return config

    def apply_lora(self, model):
        """
        Attach LoRA adapters to the model.
        """

        config = self.create_lora_config()

        model = get_peft_model(model, config)

        return model