# AI Coding – Bug Identification and Fix

## Project: AI Invoice Information Extractor

### 1. Bug Description

During testing of my AI-powered invoice extraction application, I identified an issue where the application accepted incorrect extracted information as a successful result.

The application checked whether the AI response was valid JSON but did not verify whether the extracted values were actually present in the original input.

### 2. How I Identified the Bug

I tested the application using invoice information containing:

- Amount Due: ₹27,500
- Due Date: December 25, 2026
- Payment Methods: NEFT/IMPS, UPI and Payment Link

The application returned a JSON response containing a name and category that were not visible in the supplied text.

It also treated the due date as the extracted date.

Although the application displayed `valid=True`, the extracted information was not fully accurate.

### 3. Root Cause

The original code used:

```python
j = json.loads(r)
```

This checked only whether the AI response could be parsed as JSON.

It did not validate:
- Whether the extracted information existed in the original input.
- Whether the date represented the invoice date.
- Whether missing fields were incorrectly guessed.

Another issue was that the prompt variable was declared but not used in the API request.

### 4. Solution Implemented

I improved the application by:

1. Adding clear extraction instructions.
2. Instructing the AI not to guess missing information.
3. Using null for unavailable fields.
4. Separating the invoice date from the due date.
5. Checking the required JSON keys.
6. Adding basic source-value validation.
7. Using an environment variable for API key configuration.

### 5. Testing

I tested the improved application with invoice and email inputs.

| Test | Input | Expected Result |
|---|---|---|
| 1 | Invoice with amount and due date | Extract amount and avoid treating due date as invoice date |
| 2 | Email with customer details | Extract available customer information |
| 3 | Input with missing name | Return null instead of guessing |
| 4 | Input with missing category | Return null instead of inventing a category |

### 6. Learning Outcome

Through this debugging exercise, I learned that valid JSON does not necessarily mean accurate AI extraction.

I also learned how to improve prompts, validate AI-generated information, handle missing values and troubleshoot Python applications.

### 7. Conclusion

This bug-fixing activity helped me understand the importance of checking AI-generated results rather than depending entirely on the model output.

I improved the extraction workflow by introducing clearer prompts and basic validation checks.