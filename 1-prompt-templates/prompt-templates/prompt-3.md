# Prompt 03: Professional Email Generation

**Task:** Generate a professional customer email using invoice details, including payment information and due dates.

## Weak prompt (before)

```text
Write an email to a customer about an invoice.
```

## Improved prompt (after)

```text
ROLE: You are a professional business communication assistant who specializes in writing customer emails.

TASK: Create a clear and professional invoice notification email using the information provided.

CONTEXT: I am a beginner learning how to use Generative AI for business communication. I need to send an invoice email to a customer regarding completed services and payment details.

INSTRUCTIONS / CONSTRAINTS:
- Include an appropriate email subject.
- Address the customer professionally.
- Mention the invoice number.
- Include the service or product description.
- Mention the billing period.
- Clearly display the total amount due.
- Include the payment due date.
- Mention the available payment methods.
- Use only the details provided in the input.
- Do not invent invoice numbers, amounts, dates or customer information.
- Keep the email polite, clear and concise.

INPUT DETAILS:
Customer Name: Ananya
Invoice Number: INV-2026-084
Service: Website UI/UX Redesign
Billing Period: November 1–30, 2026
Amount Due: ₹45,000
Due Date: December 18, 2026
Payment Methods: NEFT/IMPS

FORMAT / AUDIENCE / TONE:
Provide a professional email with a subject line, greeting, short body, payment details and closing. Use simple business English suitable for communicating with customers.
```

## Scores (1 to 5)

*Evaluation sheet – enter scores after testing both prompts with the same invoice details.*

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

The weak prompt did not provide sufficient information about the required email.

- It did not specify the invoice number.
- It did not mention the payment amount or due date.
- It did not define the expected email structure.
- It did not specify the communication tone.
- It did not instruct the AI to avoid inventing information.

As a result, the generated email could be incomplete or contain assumed details.

## Change made

I improved the prompt by:

1. Defining the AI's role as a business communication assistant.
2. Providing complete invoice and customer details.
3. Specifying the required email subject and structure.
4. Adding instructions for payment information.
5. Defining a professional and polite tone.
6. Instructing the AI to use only the supplied information.

## Result after change

**To be evaluated after testing.**

Compare the email generated using the weak prompt with the email generated using the improved prompt.

Check whether all invoice details are correct and whether the improved email follows the requested professional format.

## Honest conclusion

This activity helped me understand how Generative AI can simplify professional business communication.

I learned that providing complete information, clear instructions and a defined tone helps generate more useful emails.

I also understood that important details such as invoice numbers, payment amounts and due dates must always be verified before sending an AI-generated email.