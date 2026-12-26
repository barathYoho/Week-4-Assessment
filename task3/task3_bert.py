from transformers import pipeline
print("TASK 3 - BERT FILL-MASK")
print("=" * 40)

fill_mask = pipeline(
    "fill-mask",
    model="bert-base-uncased"
)
text = "Artificial intelligence is a [MASK] technology."

results = fill_mask(text)

print("\nInput:", text)
print("\nPredictions:")

for result in results[:5]:
    print(
        result["token_str"],
        "Score:",
        round(result["score"], 4)
    )
