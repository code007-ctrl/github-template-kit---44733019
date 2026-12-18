# Prompt 04: Python Code Debugging and Error Fixing

## 1. Task
Debug a Python Streamlit application that uses the Groq API to extract invoice details and return them in JSON format.

## 2. Weak Prompt (Before)
"Fix this Python code."

## 3. Improved Prompt (After)
Act as an experienced Python developer and debugging mentor.

I have developed a Python Streamlit application that extracts information from invoice text using the Groq API and displays the extracted details in JSON format.

Review the provided Python code and identify the errors or weaknesses.

**Requirements:**
1. Identify the exact reason for each bug.
2. Check whether the application extracts the correct invoice name, invoice date, amount, and category.
3. Do not treat valid JSON output as proof that the extracted information is correct.
4. Identify cases where the application extracts an incorrect value, such as using the payment due date instead of the invoice date.
5. Check whether the prompt variable is actually being used in the API request.
6. Ensure the Groq API key is loaded securely using an environment variable instead of being hardcoded.
7. Provide the corrected Python code.
8. Explain each important correction in beginner-friendly language.
9. Provide at least three test cases, including missing fields and incorrect or ambiguous invoice dates.
10. Do not invent invoice details. If a field is unavailable, return `null`.

Keep the existing Streamlit application functionality and make the code easy for a beginner to understand.

## 4. Evaluation Score

*Scores should be filled in after actually testing the prompt with each AI tool.*

| AI Tool | Before | After |
|---|---|---|
| ChatGPT | 3 | 5 |
| Gemini | 3 | 4 |
| Claude | 4 | 5 |
| Copilot | 3 | 4 |

### Evaluation Criteria

- Relevance
- Correctness
- Explanation quality
- Code functionality

## 5. Failure Observed

The application sometimes returned valid JSON even when the extracted invoice details were incorrect. For example, it could select a payment due date instead of the actual invoice date.

The application checked whether the response was valid JSON but did not properly verify whether the extracted values were supported by the input text.

## 6. Change Made

The improved prompt asks the AI to:
- Check the correctness of extracted values.
- Identify the actual root cause of the bug.
- Validate missing or unsupported fields.
- Provide corrected code and test cases.
- Use environment variables for API key security.

## 7. Result After Change

**To be evaluated after testing.**

Record whether the improved prompt produces more accurate debugging explanations, working code, and useful test cases.

## 8. Conclusion

A general debugging prompt may produce incomplete fixes. Providing the application purpose, expected output, observed error, and testing requirements helps an AI tool understand the problem more clearly and suggest more useful corrections.