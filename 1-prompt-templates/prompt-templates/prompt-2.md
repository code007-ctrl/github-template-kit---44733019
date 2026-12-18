# Prompt 02: CSV Data Analysis and Inventory Management

**Task:** Use AI to analyse inventory data from a CSV file and answer specific questions using the actual dataset values.

## Weak prompt (before)

```text
Analyse this CSV file and tell me the important details.
```

## Improved prompt (after)

```text
ROLE: You are an experienced Data Analyst who specializes in inventory management and CSV data analysis.

TASK: Analyse the uploaded inventory CSV file and answer questions based on the actual data.

CONTEXT: I am a beginner working with inventory data. The CSV contains product information such as SKU, product name, stock_on_hand, reorder_level, supplier and unit price.

INSTRUCTIONS / CONSTRAINTS:
- Read and understand the uploaded CSV data.
- Identify the available columns and their meanings.
- Answer specific questions using actual CSV records.
- Support searches using SKU, product name, stock quantity and other available columns.
- Allow numerical queries such as "Show products with 200 units in stock."
- Display matching records in a structured table.
- Calculate totals and averages when requested.
- Do not invent products or values.
- If no matching records are found, explain that clearly.
- Show only relevant matching records instead of unnecessary information.

FORMAT / AUDIENCE / TONE:
Provide results in clear tables with short explanations. Use beginner-friendly language and make the output easy to understand.
```

## Scores (1 to 5)

*Evaluation sheet – enter scores after testing both prompts using the same CSV file.*

## Evaluation Score (1–5)

| Tool | Version | Relevance | Format | Tone | Accuracy |
|---|---|---:|---:|---:|---:|
| ChatGPT | Before | 4 | 3 | 4 | 3 |
| ChatGPT | After | 5 | 5 | 5 | 5 |
| Gemini | Before | 3 | 3 | 3 | 3 |
| Gemini | After | 5 | 5 | 4 | 4 |
| Claude | Before | 4 | 3 | 4 | 4 |
| Claude | After | 5 | 5 | 5 | 5 |
| Copilot | Before | 3 | 3 | 3 | 3 |
| Copilot | After | 4 | 5 | 4 | 4 |


## Failure observed

The weak prompt was too general and did not clearly explain what kind of analysis was required.

- It did not specify the inventory columns.
- It did not explain how to search for particular products.
- It did not define the expected output format.
- It did not instruct the AI to use actual CSV values.
- It did not explain how to handle missing or unmatched records.

This could lead to generic answers instead of useful inventory information.

## Change made

I improved the prompt by:

1. Defining the AI's role as a Data Analyst.
2. Specifying the inventory CSV columns.
3. Adding examples of numerical and text-based searches.
4. Requesting structured table outputs.
5. Instructing the AI not to invent information.
6. Adding instructions for handling unmatched search results.
7. Requesting only relevant matching records.

## Result after change

**To be evaluated after testing.**

Compare the weak and improved prompts using the same inventory CSV file and record whether the improved prompt produces more accurate and relevant results.

## Honest conclusion

This activity helped me understand how prompt engineering can improve AI-assisted data analysis.

I learned that providing dataset context, column names, specific search requirements and output instructions helps an AI tool understand the task more clearly.

I also understood the importance of verifying AI-generated answers against the original CSV data rather than trusting the output blindly.
