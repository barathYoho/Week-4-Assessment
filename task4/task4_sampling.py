import json
import os
from openai import OpenAI
if not os.getenv("OPENAI_API_KEY"):
    print("API key is missing. Set OPENAI_API_KEY before running this experiment.")
    raise SystemExit

client = OpenAI()
PROMPT = """
Write a creative short story in 3 sentences about a robot
that learns the importance of friendship.
"""
temperatures = [0, 0.7, 1.2]
top_p_values = [0.3, 0.95]
repeats = 5

results = []
for temperature in temperatures:
    for top_p in top_p_values:
        print(f"\nTemperature: {temperature}, Top-p: {top_p}")

        for run in range(1, repeats + 1):
            try:
                response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[
                        {"role": "user", "content": PROMPT}
                    ],
                    temperature=temperature,
                    top_p=top_p
                )

                story = response.choices[0].message.content

                results.append({
                    "temperature": temperature,
                    "top_p": top_p,
                    "run": run,
                    "output": story
                })

                print(f"Run {run}: {story}")

            except Exception as error:
                print(f"Run {run} failed: {error}")

                results.append({
                    "temperature": temperature,
                    "top_p": top_p,
                    "run": run,
                    "error": str(error)
                })

with open("task4/sampling_results.json", "w", encoding="utf-8") as file:
    json.dump(results, file, indent=4, ensure_ascii=False)

print("\nExperiment finished.")
print("Results saved to task4/sampling_results.json")


