import json
import os
from pathlib import Path
from openai import OpenAI
BASE_DIR = Path(__file__).resolve().parent
MODEL = "gpt-4o-mini"
PROBLEMS = [
    {
        "question": "A shop has 20 pens. It sells 7 pens and then buys 5 more. How many pens does it have?",
        "answer": "18"
    },
    {
        "question": "A worker earns Rs. 800 per day. How much does the worker earn in 6 days?",
        "answer": "4800"
    },
    {
        "question": "There are 45 students divided equally into 5 groups. How many students are in each group?",
        "answer": "9"
    },
    {
        "question": "A bus has 30 passengers. At the next stop, 12 get off and 8 get on. How many passengers are on the bus?",
        "answer": "26"
    },
    {
        "question": "A notebook costs Rs. 40. What is the total cost of 7 notebooks?",
        "answer": "280"
    }
]
def ask_model(client, question, step_by_step):
    if step_by_step:
        instruction = (
            "Solve the problem carefully. Think step by step internally, "
            "then provide a brief explanation and the final answer."
        )
    else:
        instruction = "Answer the problem directly with the final answer."

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": instruction},
            {"role": "user", "content": question}
        ],
        temperature=0
    )

    return response.choices[0].message.content.strip()

def main():
    if not os.getenv("OPENAI_API_KEY"):
        print("ERROR: OPENAI_API_KEY is missing.")
        print("Configure your API key before running the experiment.")
        return

    client = OpenAI()
    results = []

    for index, problem in enumerate(PROBLEMS, start=1):
        print(f"\nProblem {index}: {problem['question']}")

        direct = ask_model(client, problem["question"], False)
        step = ask_model(client, problem["question"], True)

        print("\nWithout step-by-step instruction:")
        print(direct)

        print("\nWith step-by-step instruction:")
        print(step)

        results.append({
            "problem": problem["question"],
            "expected_answer": problem["answer"],
            "direct_answer": direct,
            "step_by_step_answer": step
        })

    output_file = BASE_DIR / "cot_results.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print(f"\nResults saved to {output_file}")

if __name__ == "__main__":
    main()

