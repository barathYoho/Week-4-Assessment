# Week 4 – Task 1: Models, Tokens and Cost

## 1. Objective

The objective of this task is to understand foundation models, tokenization, context windows and API pricing. I compared four popular LLM families and used Python to measure token usage for different types of text.

## 2. Model Comparison

| Model Family | Owner | Weights | Example Model | Context Window |
| GPT | OpenAI | Closed | GPT-6 Luna | 1,050,000 |
| Claude | Anthropic | Closed | Claude Opus 5.5 | 1,000,000 |
| Llama | Meta | Open-weight | Llama 4 Scout | Up to 10,000,000 (experimental extended context) |
| Gemini | Google | Closed | Gemini 2.5 Pro | 1,048,576 |

### Strengths

- GPT: Reasoning, coding, structured outputs and API integration.
- Claude: Long-document processing, coding and reasoning.
- Llama: Customization and deployment on private infrastructure.
- Gemini: Multimodal processing and long-context tasks.

Note: Context windows depend on the specific model version and deployment. Llama's extended-context figure is not the same as its standard published context length.

## 3. Token Counting Experiment

I used the `tiktoken` library with the `cl100k_base` encoding to count tokens in five different text samples.

| Text Type | Words | Tokens | Words per Token |
| Sentence | 9 | 10 | 0.900 |
| Paragraph | 40 | 48 | 0.833 |
| Page | 290 | 356 | 0.815 |
| JSON | 18 | 55 | 0.327 |
| Tamil Sentence | 7 | 85 | 0.082 |

### Observations

1. English text generally uses approximately one token per word.
2. JSON uses additional tokens for punctuation, keys and symbols.
3. Tamil text required more tokens compared with English text.
4. Token usage depends on the tokenizer and the language.
5. Words per token is an approximate measurement.

## 4. Context Window Comparison

I checked whether the five text samples fit within 8K and 128K context windows.

| Text | Tokens | 8K Context | 128K Context |
| Sentence | 10 | Yes | Yes |
| Paragraph | 48 | Yes | Yes |
| Page | 356 | Yes | Yes |
| JSON | 55 | Yes | Yes |
| Tamil Sentence | 85 | Yes | Yes |

All five samples fit within both context windows.

## 5. Monthly API Cost Calculation

Assumptions:

- Daily chats: 1,000
- Input tokens per chat: 1,500
- Output tokens per chat: 400
- Monthly period: 30 days
- Example input price: $0.10 per million tokens
- Example output price: $0.50 per million tokens

### Monthly Token Usage

Input tokens:

1,000 × 1,500 × 30 = 45,000,000

Output tokens:

1,000 × 400 × 30 = 12,000,000

### Cost

Input cost:

45,000,000 / 1,000,000 × $0.10 = $4.50

Output cost:

12,000,000 / 1,000,000 × $0.50 = $6.00

Total monthly cost:

$4.50 + $6.00 = **$10.50**

These are example rates, not a universal price for all models.

## 6. Model Recommendations

### Public Customer-Support Bot – GPT

1. Easy integration using an API.
2. Supports structured responses.
3. Useful for answering customer questions.
4. No need to manage model infrastructure.
5. Suitable for applications requiring scalable customer support.

### Private On-Premise Tool – Llama

1. Open-weight models can be downloaded.
2. Can be deployed on company infrastructure.
3. Allows customization for internal requirements.
4. Provides greater control over data handling.
5. Suitable for organizations with sufficient computing resources.

## 7. Conclusion

Through this task, I learned about different foundation model families, tokenization, context windows and API pricing. I also observed that different languages and formats use different numbers of tokens. The Python program successfully calculated token counts and estimated monthly API costs.

## 8. Official References

- OpenAI: https://developers.openai.com/api/docs/models
- OpenAI Pricing: https://developers.openai.com/api/docs/pricing
- Anthropic Context Windows: https://platform.claude.com/docs/en/build-with-claude/context-windows
- Meta Llama: https://www.llama.com/
- Google Gemini: https://ai.google.dev/gemini-api/docs/models
- Google Gemini Pricing: https://ai.google.dev/gemini-api/docs/pricing

Accessed: 24 December 2026.

## 9. Files Submitted

- task1.py
- requirements.txt
- task1_output.txt
- task1_report.md