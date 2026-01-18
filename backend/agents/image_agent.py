import os
from fastapi import UploadFile, HTTPException
from datetime import datetime


# Allowed image types
ALLOWED_EXTENSIONS = {".png", ".jpg", ".jpeg"}

# Image upload directory
UPLOAD_DIR = "backend/static/uploads"


def process_image(
    case_id: str,
    image: UploadFile,
    modality: str,
    anatomy: str
) -> dict:
    """
    Validates and saves the uploaded image.
    Returns image context for downstream agents.
    """

    # 1. Validate image presence
    if image is None:
        raise HTTPException(status_code=400, detail="No image file provided")

    # 2. Validate extension
    _, ext = os.path.splitext(image.filename.lower())
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Invalid image format. Only PNG and JPG allowed."
        )

    # 3. Ensure upload directory exists
    os.makedirs(UPLOAD_DIR, exist_ok=True)

    # 4. Create unique image filename
    timestamp = datetime.utcnow().strftime("%Y%m%d%H%M%S")
    filename = f"{case_id}_{timestamp}{ext}"
    image_path = os.path.join(UPLOAD_DIR, filename)

    # 5. Save image to disk
    with open(image_path, "wb") as buffer:
        buffer.write(image.file.read())

    # 6. Return structured image context
    return {
        "case_id": case_id,
        "image_path": image_path,
        "modality": modality,
        "anatomy": anatomy
    }
