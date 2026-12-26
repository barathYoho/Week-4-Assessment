from transformers import pipeline
print("TASK 3 - GPT-2 TEXT GENERATION")
print("=" * 40)
generator = pipeline(
    "text-generation",
    model="gpt2"
)
prompt = "Artificial intelligence is changing the world because"
results = generator(
    prompt,
    max_new_tokens=50,
    num_return_sequences=1,
    do_sample=True,
    temperature=0.7,
    pad_token_id=50256
)
print("\nInput Prompt:")
print(prompt)
print("\nGenerated Text:")
print(results[0]["generated_text"])
