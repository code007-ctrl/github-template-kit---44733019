
import streamlit as st
import json
import os
import re
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

st.title("AI Invoice Information Extractor")

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("Please configure your GROQ_API_KEY.")
    st.stop()

client = Groq(api_key=api_key)

t = st.text_area("Paste a messy invoice/email")

if st.button("Extract") and t.strip():

    prompt = f"""
    Extract information from the given text.

    Return ONLY valid JSON with exactly these keys:
    name, date, amount, category.

    Rules:
    1. Extract only information explicitly present in the text.
    2. Do not guess or invent missing information.
    3. Use null if a field is not available.
    4. For date, extract the invoice date, not the due date.
    5. Return the original value as written in the text.

    Input:
    {t}

    Example output:
    {{
        "name": null,
        "date": null,
        "amount": "₹27,500",
        "category": null
    }}
    """

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[{"role": "user", "content": prompt}],
            temperature=0
        )

        result = response.choices[0].message.content
        data = json.loads(result)

        required_keys = {"name", "date", "amount", "category"}

        if not isinstance(data, dict) or set(data.keys()) != required_keys:
            st.error("Invalid extraction format.")
        else:
            # Check whether extracted values are supported by input
            def normalize(value):
                return re.sub(r"[^a-zA-Z0-9]", "", str(value)).lower()

            errors = []

            for key, value in data.items():
                if value is not None:
                    if not isinstance(value, str) or not value.strip():
                        errors.append(f"Invalid value for {key}")
                    elif normalize(value) not in normalize(t):
                        errors.append(f"Unsupported extracted value: {key}")

            if errors:
                st.error("Extraction needs verification.")
                for error in errors:
                    st.write(error)
            else:
                st.success("Extraction completed and validated!")
                st.json(data)

    except json.JSONDecodeError:
        st.error("AI returned invalid JSON. Please try again.")

    except Exception as e:
        st.error(f"Extraction failed: {e}")
