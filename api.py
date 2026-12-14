import torch , re
def extract_answer(response):
    match = re.search(r"\b(yes|no|maybe)\b", response, re.IGNORECASE)
    if match:
        return match.group(1).lower()
    else:
        return "maybe <No answer found>"  

def predict_answer(model, tokenizer, context, question):
    messages = [
        {
            "role": "system",
            "content": (
                "Answer the biomedical question using the context. "
                "Return exactly one word: yes, no, or maybe."
            )
        },
        {
            "role": "user",
            "content": f"Context:\n{context}\n\nQuestion:\n{question}\n\nAnswer:"
        }
    ]

    prompt = tokenizer.apply_chat_template(
        messages,
        tokenize=False,
        add_generation_prompt=True
    )

    inputs = tokenizer(
        prompt,
        return_tensors="pt",
        truncation=True,
        max_length=512
    ).to(model.device)

    model.eval()

    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=8,
            do_sample=False,
            pad_token_id=tokenizer.eos_token_id
        )

    generated = outputs[0][inputs["input_ids"].shape[1]:]

    response = tokenizer.decode(
        generated,
        skip_special_tokens=True
    )

    return extract_answer(response)

