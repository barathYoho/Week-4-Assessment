import tiktoken
import json
tokenizer = tiktoken.get_encoding("cl100k_base")

sentence = "Large language models can understand and generate human language."
paragraph = """
Large language models are trained using huge amounts of text data.
They learn patterns in language and use those patterns to generate
answers, summaries, translations and other useful content.
However, their answers are not always correct and should be checked.
"""
page = """
Artificial Intelligence is becoming an important part of modern technology.
Large Language Models are one of the major developments in this field.
They are trained using large collections of text, code and other data.

A language model processes text by dividing it into smaller units called
tokens. A token can be a complete word, part of a word, punctuation or
another character group. The model uses these tokens to understand the
input and generate a suitable response.

Transformer architecture is commonly used in modern language models.
Self-attention helps the model understand relationships between different
tokens in a sentence. Multi-head attention allows the model to focus on
different relationships at the same time.

There are several popular model families available today. GPT is developed
by OpenAI, Claude is developed by Anthropic, Gemini is developed by Google
and Llama is developed by Meta. These models have different capabilities,
context windows, pricing and deployment options.

Some models are available through cloud APIs, while open-weight models can
be downloaded and deployed on suitable hardware. The choice depends on
the application, privacy requirements, available budget and performance.

Tokens are also important when calculating API costs. Most providers charge
separately for input and output tokens. Applications that receive many
requests should monitor token usage to control their monthly expenses.

A context window is the maximum amount of information a model can process
in a request. A larger context window is useful when working with long
documents, large conversations or multiple files. However, using more
tokens can increase the cost of an API request.

Before using an LLM in a real application, developers should test its
accuracy, response quality, speed and limitations. They should also check
whether the model is suitable for their users and business requirements.
"""

json_text = json.dumps({
    "name": "David",
    "skills": ["Python", "SQL", "Machine Learning", "FastAPI"],
    "experience": 3,
    "location": "Chennai",
    "available": True
}, indent=4)
tamil_sentence = "செயற்கை நுண்ணறிவு தொழில்நுட்பம் இன்று வேகமாக வளர்ந்து வருகிறது."

texts = {
    "Sentence": sentence,
    "Paragraph": paragraph,
    "Page": page,
    "JSON": json_text,
    "Tamil Sentence": tamil_sentence
}
def count_tokens(text):
    tokens = tokenizer.encode(text)
    words = len(text.split())
    token_count = len(tokens)
    if token_count > 0:
        words_per_token = words / token_count
    else:
        words_per_token = 0

    return words, token_count, words_per_token
print("=" * 65)
print("TASK 1 - TOKEN COUNTING")
print("=" * 65)
token_results = {}
for name, text in texts.items():
    words, tokens, ratio = count_tokens(text)
    token_results[name] = tokens
    print(f"\nText Type: {name}")
    print(f"Words: {words}")
    print(f"Tokens: {tokens}")
    print(f"Words per Token: {ratio:.3f}")
print("\n" + "=" * 65)
print("CONTEXT WINDOW COMPARISON")
print("=" * 65)

for name, tokens in token_results.items():
    fits_8k = tokens <= 8192
    fits_128k = tokens <= 128000
    print(f"\n{name}: {tokens} tokens")
    print(f"Fits in 8K context: {'Yes' if fits_8k else 'No'}")
    print(f"Fits in 128K context: {'Yes' if fits_128k else 'No'}")

def estimate_cost(input_tokens, output_tokens, price_in, price_out):
    input_cost = (input_tokens / 1_000_000) * price_in
    output_cost = (output_tokens / 1_000_000) * price_out
    total_cost = input_cost + output_cost
    return input_cost, output_cost, total_cost

print("\n" + "=" * 65)
print("MONTHLY API COST ESTIMATION")
print("=" * 65)

price_in = 0.10
price_out = 0.50
chats_per_day = 1000
input_per_chat = 1500
output_per_chat = 400
days_per_month = 30
monthly_input = chats_per_day * input_per_chat * days_per_month
monthly_output = chats_per_day * output_per_chat * days_per_month
input_cost, output_cost, total_cost = estimate_cost(
    monthly_input,
    monthly_output,
    price_in,
    price_out
)

print(f"Chats per day: {chats_per_day}")
print(f"Input tokens per chat: {input_per_chat}")
print(f"Output tokens per chat: {output_per_chat}")
print(f"\nMonthly input tokens: {monthly_input:,}")
print(f"Monthly output tokens: {monthly_output:,}")
print(f"\nInput cost: ${input_cost:.2f}")
print(f"Output cost: ${output_cost:.2f}")
print(f"Total monthly cost: ${total_cost:.2f}")
print("\nTask 1 completed successfully!")



