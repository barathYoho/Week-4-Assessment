
# Bad Prompt Improvements

## 1. Ticket Classification

**Bad Prompt:**
Classify this ticket.

**Improved Prompt:**
You are a customer support ticket classifier.

Classify the given ticket into exactly one category:
Billing, Technical or Account.

Also assign one priority:
Low, Medium or High.

Return the result as valid JSON with two fields:
category and priority.

Do not include explanations outside the JSON.

**Improvement:**
The improved prompt defines the role, available categories, priority values and output format.

---

## 2. Resume Information Extraction

**Bad Prompt:**
Read this resume and tell me about the person.

**Improved Prompt:**
Extract the following details from the resume:
- Candidate name
- Technical skills as a list of strings
- Total years of experience as an integer

Return only valid JSON using these exact keys:
name, skills, years_experience.

Do not guess missing information.

**Improvement:**
The improved prompt specifies exactly which details to extract and how to structure them.

---

## 3. Mathematical Word Problem

**Bad Prompt:**
Solve this problem.

**Improved Prompt:**
Read the mathematical word problem carefully.
Identify the given values, select the correct operation, and calculate the answer.
Check the calculation before responding.
Provide a brief explanation and the final answer with the correct unit.

**Improvement:**
The improved prompt gives clear instructions and requests a checked answer with a brief explanation.
