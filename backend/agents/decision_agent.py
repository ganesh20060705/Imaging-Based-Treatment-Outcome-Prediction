"""
decision_agent.py

This agent is responsible for:
- Selecting the correct ML model
- Running prediction
- Calculating confidence and risk level
"""

from typing import Dict


def select_model(modality: str, anatomy: str) -> str:
    """
    Selects ML model based on modality and anatomy.
    Rule-based for MVP.
    """

    if modality == "X-ray" and anatomy == "Chest":
        return "CNN-Chest-v1"

    if modality == "MRI" and anatomy == "Brain":
        return "CNN-Brain-v1"

    if modality == "CT":
        return "CNN-CT-v1"

    # Default fallback model
    return "CNN-General-v1"


def run_inference(model_name: str, image_path: str) -> Dict:
    """
    Runs ML inference.
    For MVP, this is a stub (dummy prediction).
    """

    # TODO: Replace with real ML inference later

    prediction = "Positive Treatment Response"
    confidence = 0.84

    return {
        "prediction": prediction,
        "confidence": confidence
    }


def predict_outcome(image_context: Dict) -> Dict:
    """
    Main decision function.
    This is where prediction happens.
    """

    # 1. Extract required information
    modality = image_context.get("modality")
    anatomy = image_context.get("anatomy")
    image_path = image_context.get("image_path")

    # 2. Select appropriate ML model
    model_used = select_model(modality, anatomy)

    # 3. Run inference
    inference_result = run_inference(model_used, image_path)

    prediction = inference_result["prediction"]
    confidence = inference_result["confidence"]

    # 4. Determine risk level
    risk_level = "Low" if confidence >= 0.6 else "High"

    # 5. Return structured decision result
    return {
        "prediction": prediction,
        "confidence": confidence,
        "risk_level": risk_level,
        "model_used": model_used
    }
