"""
explanation_agent.py

This agent uses an LLM to generate a clinician-friendly explanation
based strictly on prediction results.
"""

import os
from openai import OpenAI

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def generate_explanation(
    prediction: str,
    confidence: float,
    risk_level: str
) -> str:
    """
    Generates an explanation using LLM.
    LLM is strictly constrained to explanation only.
    """

    confidence_percent = int(confidence * 100)

    prompt = f"""
You are a clinical AI assistant.

Task:
Explain the following AI prediction in simple, neutral medical language.

Rules:
- Do NOT give medical advice
- Do NOT suggest treatment
- Do NOT add new information
- Base explanation ONLY on provided data

Prediction: {prediction}
Confidence: {confidence_percent}%
Risk Level: {risk_level}

Provide a short, clear explanation suitable for a clinician dashboard.
"""

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a safe clinical AI explainer."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.2
        )

        return response.choices[0].message.content.strip()

    except Exception as e:
        # Fallback explanation (VERY IMPORTANT for production safety)
        return (
            f"The AI model predicts {prediction.lower()} with "
            f"a confidence of {confidence_percent}%. "
            "This explanation was generated using a fallback due to "
            "temporary unavailability of the language model."
        )
