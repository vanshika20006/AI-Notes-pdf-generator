from transformers import pipeline

generator = pipeline(
    "text-generation",
    model="facebook/bart-large-cnn",
    max_length=600,
    do_sample=True,
    temperature=0.7
)

def generate_ai_text(prompt):
    result = generator(prompt)
    return result[0]["generated_text"]
