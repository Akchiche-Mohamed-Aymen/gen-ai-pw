import torch , pickle
from transformers import AutoTokenizer, AutoModelForCausalLM

ADAPTER_ID = "auukjkjk/pubmedqa-qwen-grpo"
BASE_MODEL_ID = "Qwen/Qwen2.5-1.5B-Instruct"
try:
    tokenizer = AutoTokenizer.from_pretrained(ADAPTER_ID)
    model = AutoModelForCausalLM.from_pretrained(
        ADAPTER_ID,
        dtype=torch.float32,
        device_map="auto"
    )

    with open("tokenizer.pkl", "wb") as f:
        pickle.dump(tokenizer, f)

    with open("model.pkl", "wb") as f:
        pickle.dump(model, f)
except Exception as e:
    print(f"Error occurred while saving the model or tokenizer: {e}")
