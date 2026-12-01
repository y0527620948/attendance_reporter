import io
import re
from pathlib import Path

import pymupdf
import pytesseract
from PIL import Image


class OCRService:
    @staticmethod
    def clean_text(raw_text: str) -> str:
        if not raw_text:
            return ""

        cleaned = re.sub(r"[ \t]+", " ", raw_text)
        cleaned = re.sub(r"\r\n", "\n", cleaned)
        cleaned = re.sub(r"\n\s*\n+", "\n", cleaned)
        return cleaned.strip()

    def extract_and_clean(self, file_path: str) -> str:
        path = Path(file_path)
        if not path.is_file():
            raise FileNotFoundError(f"הקובץ לא נמצא בנתיב: {path}")

        if path.suffix.lower() != ".pdf":
            return self.clean_text(path.read_text(encoding="utf-8"))

        page_texts = []
        with pymupdf.open(path) as document:
            for page in document:
                image_bytes = page.get_pixmap(dpi=300).tobytes("png")
                with Image.open(io.BytesIO(image_bytes)) as image:
                    page_texts.append(
                        pytesseract.image_to_string(image, lang="heb+eng")
                    )

        return self.clean_text("\n".join(page_texts))