import json
import os
from pathlib import Path
from openai import OpenAI

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "golden_tickets.json"
PROMPT_DIR = BASE_DIR / "prompts"
MODEL = "gpt-4o-mini"
def load_json(path):
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)
def classify_ticket(client, prompt_template, ticket):
    prompt = prompt_template.replace("{ticket}", ticket)
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    result = response.choices[0].message.content.strip()
    if result.startswith("```"):
        result = result.replace("```json", "").replace("```", "").strip()
    return json.loads(result)
def evaluate_prompt(client, prompt_file, tickets):
    prompt_template = prompt_file.read_text(encoding="utf-8")
    correct = 0
    invalid = 0
    print(f"\nEvaluating {prompt_file.name}")
    print("-" * 45)
    for item in tickets:
        try:
            prediction = classify_ticket(
                client,
                prompt_template,
                item["ticket"]
            )
            category_correct = (
                prediction.get("category") == item["category"]
            )
            priority_correct = (
                prediction.get("priority") == item["priority"]
            )

            is_correct = category_correct and priority_correct

            if is_correct:
                correct += 1
            print(
                f"Ticket {item['id']}: "
                f"Expected=({item['category']}, {item['priority']}) "
                f"Predicted=({prediction.get('category')}, "
                f"{prediction.get('priority')}) "
                f"Correct={is_correct}"
            )
        except (json.JSONDecodeError, AttributeError, TypeError, KeyError) as error:
            invalid += 1
            print(f"Ticket {item['id']}: Invalid response - {error}")

    total = len(tickets)
    accuracy = (correct / total) * 100 if total else 0

    print(f"\nCorrect: {correct}/{total}")
    print(f"Invalid responses: {invalid}")
    print(f"Accuracy: {accuracy:.2f}%")

    return {
        "prompt": prompt_file.name,
        "correct": correct,
        "total": total,
        "invalid": invalid,
        "accuracy": round(accuracy, 2)
    }
def main():
    if not os.getenv("OPENAI_API_KEY"):
        print("ERROR: OPENAI_API_KEY is missing.")
        print("Configure your API key before running the experiment.")
        return

    tickets = load_json(DATA_FILE)
    client = OpenAI()

    results = []

    for version in ["prompt_v1.txt", "prompt_v2.txt", "prompt_v3.txt"]:
        prompt_file = PROMPT_DIR / version
        results.append(
            evaluate_prompt(client, prompt_file, tickets)
        )

    output_file = BASE_DIR / "classification_results.json"
    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print("\nFINAL COMPARISON")
    print("=" * 45)

    for result in results:
        print(
            f"{result['prompt']}: "
            f"{result['correct']}/{result['total']} "
            f"({result['accuracy']}%)"
        )

    print(f"\nResults saved to: {output_file}")

if __name__ == "__main__":
    main()


