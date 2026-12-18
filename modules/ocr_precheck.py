
"""Step 1: read text from an uploaded document image.

preprocess()  -> cleans the image so the OCR engine can read it better
run_ocr()     -> runs Tesseract and returns text + how confident it is
"""
import cv2
import numpy as np
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def preprocess(image_bytes: bytes) -> np.ndarray:
    """Turn raw uploaded file bytes into a clean black-and-white image."""

    # 1. Decode: bytes from the uploader -> a NumPy array of pixels
    array = np.frombuffer(image_bytes, dtype=np.uint8)
    image = cv2.imdecode(array, cv2.IMREAD_COLOR)

    if image is None:
        raise ValueError("Could not read the file as an image.")

    # 2. Grayscale: OCR only needs light/dark, colour is just noise
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 3. Upscale small images: Tesseract works best when letters are
    #    roughly 30+ pixels tall
    height, width = gray.shape
    if width < 1500:
        scale = 1500 / width
        gray = cv2.resize(gray, None, fx=scale, fy=scale,
                          interpolation=cv2.INTER_CUBIC)

    # 4. Denoise: removes speckles from phone-camera photos
    gray = cv2.fastNlMeansDenoising(gray, h=15)

    # 5. Adaptive threshold: each small region picks its own black/white
    #    cut-off, so shadows and uneven lighting don't wipe out the text
    binary = cv2.adaptiveThreshold(
        gray, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        blockSize=31,
        C=15,
    )

    return binary


def run_ocr(image: np.ndarray, lang: str = "mar+hin+eng") -> dict:
    """Run Tesseract and return the text plus per-word confidence."""

    # image_to_data gives one row per detected word, with a confidence 0-100
    data = pytesseract.image_to_data(
        image,
        lang=lang,
        config="--oem 3 --psm 6",
        output_type=pytesseract.Output.DICT,
    )

    words, confidences = [], []
    for text, conf in zip(data["text"], data["conf"]):
        text = text.strip()
        conf = float(conf)
        if text and conf >= 0:          # conf = -1 means "not a word"
            words.append(text)
            confidences.append(conf)

    average = sum(confidences) / len(confidences) if confidences else 0.0

    return {
        "text": pytesseract.image_to_string(
            image, lang=lang, config="--oem 3 --psm 6"
        ),
        "words": words,
        "confidences": confidences,
        "average_confidence": round(average, 1),
    }
