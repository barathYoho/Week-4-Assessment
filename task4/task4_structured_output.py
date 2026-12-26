import json
import os
from openai import OpenAI
from pydantic import BaseModel, ValidationError
class ResumeData(BaseModel):
    name: str
    skills: list[str]
    years_experience: int

if not os.getenv("OPENAI_API_KEY"):
    print("API key is missing. Set OPENAI_API_KEY before running.")
    raise SystemExit
client = OpenAI()
with open("task4/data/resumes.json", "r", encoding="utf-8") as file:
    resumes = json.load(file)
def extract_resume(resume_text, json_mode=False):
    prompt = f"""
Extract the candidate details from this resume.
Resume:
{resume_text}
Return exactly these fields:
- name
- skills (a list of strings)
- years_experience (an integer)

Return only valid JSON. Do not add extra fields.
"""

    options = {
        "model": "gpt-4o-mini",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0
    }

    if json_mode:
        options["response_format"] = {"type": "json_object"}

    response = client.chat.completions.create(**options)
    return response.choices[0].message.content


results = {
    "plain_prompting": [],
    "json_mode": []
}

invalid_counts = {
    "plain_prompting": 0,
    "json_mode": 0
}

for item in resumes:
    print(f"\nResume {item['id']}")

    for mode in ["plain_prompting", "json_mode"]:
        use_json_mode = mode == "json_mode"

        try:
            output = extract_resume(item["resume"], use_json_mode)
            parsed = ResumeData.model_validate_json(output)

            record = {
                "id": item["id"],
                "output": parsed.model_dump(),
                "valid": True
            }

            print(f"{mode}: Valid output")
            print(parsed.model_dump())

        except (ValidationError, ValueError, json.JSONDecodeError) as error:
            invalid_counts[mode] += 1
            record = {
                "id": item["id"],
                "output": output if "output" in locals() else None,
                "valid": False,
                "error": str(error)
            }
            print(f"{mode}: Invalid output - {error}")

        except Exception as error:
            invalid_counts[mode] += 1
            record = {
                "id": item["id"],
                "valid": False,
                "error": str(error)
            }
            print(f"{mode}: API or other error - {error}")

        results[mode].append(record)

summary = {
    "results": results,
    "invalid_counts": invalid_counts,
    "total_resumes": len(resumes)
}

with open("task4/structured_output_results.json", "w", encoding="utf-8") as file:
    json.dump(summary, file, indent=4, ensure_ascii=False)

print("\nInvalid output summary:")
print(f"Plain prompting: {invalid_counts['plain_prompting']}/5")
print(f"JSON mode: {invalid_counts['json_mode']}/5")
print("\nResults saved to task4/structured_output_results.json")


