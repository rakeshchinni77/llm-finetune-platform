from transformers import AutoModelForCausalLM, AutoTokenizer
from transformers import BitsAndBytesConfig
from peft import prepare_model_for_kbit_training
import torch


class ModelLoader:
    """
    Loads base LLM model and tokenizer.
    Works for both CPU and GPU environments.
    """

    def __init__(self, model_name: str = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"):
        self.model_name = model_name

    def load_tokenizer(self):

        tokenizer = AutoTokenizer.from_pretrained(
            self.model_name,
            use_fast=True,
        )

        if tokenizer.pad_token is None:
            tokenizer.pad_token = tokenizer.eos_token

        return tokenizer

    def load_model(self):

        # GPU MODE
        if torch.cuda.is_available():

            print("GPU detected → using 4bit quantization")

            bnb_config = BitsAndBytesConfig(
                load_in_4bit=True,
                bnb_4bit_use_double_quant=True,
                bnb_4bit_quant_type="nf4",
                bnb_4bit_compute_dtype=torch.float16,
            )

            model = AutoModelForCausalLM.from_pretrained(
                self.model_name,
                quantization_config=bnb_config,
                device_map="auto",
            )

            model = prepare_model_for_kbit_training(model)

        # CPU MODE
        else:

            print("CPU detected → loading normal model")

            model = AutoModelForCausalLM.from_pretrained(
                self.model_name,
                device_map="cpu",
                torch_dtype=torch.float32,
            )

        return model

    def load_model_and_tokenizer(self):

        tokenizer = self.load_tokenizer()
        model = self.load_model()

        return model, tokenizer