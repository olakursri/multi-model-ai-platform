# models/llama.py

def generate(prompt: str) -> str:
    """
    Mock LLaMA response (placeholder).
    Replace with real model later.
    """
    return f"[LLaMA - Mock Response] {prompt}"

# # models/llama.py

# from transformers import pipeline

# # Load model once (can be heavy, use smaller model initially)
# generator = pipeline(
#     "text-generation",
#     model="meta-llama/Llama-2-7b-chat-hf",  # change if needed
#     device_map="auto"
# )

# def generate(prompt: str) -> str:
#     response = generator(prompt, max_length=200, do_sample=True)
#     return response[0]["generated_text"]