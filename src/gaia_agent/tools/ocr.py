
from typing import Tuple
try:
    import pytesseract
    from PIL import Image
    from io import BytesIO
except Exception:
    pytesseract = None
    Image = None
    BytesIO = None

def ocr_image(data: bytes) -> Tuple[str, str]:
    if pytesseract is None or Image is None or BytesIO is None:
        return ("", "image")
    try:
        img = Image.open(BytesIO(data))
        text = pytesseract.image_to_string(img)
        return (text or "", "image")
    except Exception:
        return ("", "image")
