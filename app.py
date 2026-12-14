import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
import streamlit as st
from api import predict_answer
import pickle   
ADAPTER_ID = "auukjkjk/pubmedqa-qwen-grpo"


@st.cache_resource
def load_model_and_tokenizer():
    with open("tokenizer.pkl", "rb") as f:
        tokenizer = pickle.load(f)
    model = AutoModelForCausalLM.from_pretrained(
        ADAPTER_ID,
        dtype=torch.float32,
        device_map="auto"
    )
    return model, tokenizer


model, tokenizer = load_model_and_tokenizer()

st.title("Biomedical Question Answering")

with st.form("question_form"):
    context = st.text_area("Context", placeholder="Enter the context...")
    question = st.text_input("Question", placeholder="Enter your question...")
    submitted = st.form_submit_button("Answer")

if submitted:
    if not context.strip() or not question.strip():
        st.warning("Please enter both a context and a question.")
    else:
        with st.spinner("Generating answer..."):
            answer = predict_answer(model, tokenizer, context, question)
        st.subheader("Answer")
        st.write(answer)
