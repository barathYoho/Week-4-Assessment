
# Task 4 - Prompt Engineering Toolkit

## 1. Objective

This task explores prompt engineering techniques, including zero-shot prompting, few-shot prompting, chain-of-thought prompting, sampling parameters and structured outputs.

## 2. Dataset Preparation

Created two datasets:

- golden_tickets.json - 15 support tickets covering Billing, Technical and Account categories, with priorities.
- resumes.json - 5 resume paragraphs with expected structured JSON outputs.

## 3. Classification Prompt Experiments

Created three prompt versions:

- V1: Basic classification prompt.
- V2: Role, task, constraints and output format.
- V3: Few-shot prompt with three examples.

Model accuracy: Pending API execution.

## 4. Chain-of-Thought Experiment

Created task4_cot.py to compare direct prompting with prompting that requests careful step-by-step problem solving.

Five mathematical word problems are included.

Results: Pending API execution.

## 5. Sampling Experiment

Created task4_sampling.py.

Test settings:

- Temperature: 0, 0.7 and 1.2.
- Top-p: 0.3 and 0.95.
- Repetitions: 5 per combination.

Total planned generations: 30.

Results: Pending API execution.

## 6. Structured Output Experiment

Created task4_structured_output.py to compare:

- Normal prompting.
- JSON mode.

Pydantic is used to validate the extracted resume information.

Required fields:
- name
- skills
- years_experience

Invalid output counts: Pending API execution.

## 7. Bad Prompt Improvements

Documented three bad prompts and improved versions in:

prompts/bad_prompt_improvements.md

The improved prompts provide clearer instructions, constraints and output formats.

## 8. Concepts Learned

- Zero-shot prompting
- Few-shot prompting
- Role-based prompting
- Chain-of-thought prompting
- Temperature and top-p sampling
- Structured JSON output
- Pydantic validation


## 9. Execution Status

All four Python scripts passed the local syntax check.

API authentication was successful.

The classification experiment was attempted, but the API returned a 429 error because no API credits remained.

The remaining API experiments could not be completed for the same reason.

Actual model accuracy, sampling results and structured output validation results are pending.

No estimated results have been reported as actual experiment results.
