import re
from paddleocr import PaddleOCR


class OCRService:

    def __init__(self):

        self.ocr = PaddleOCR(
            use_angle_cls=True,
            lang='en',
            show_log=False
        )

    def read_plate(self, plate_crop):

        result = self.ocr.ocr(
            plate_crop
        )

        if not result:
            return None

        texts = []

        for line in result:

            for word in line:

                text = word[1][0]

                texts.append(text)

        full_text = "".join(texts).upper()

        cleaned = re.sub(
            r'[^A-Z0-9]',
            '',
            full_text
        )

        # REMOVE COUNTRY MARK
        cleaned = cleaned.replace("PL", "")

        print(f"OCR: {cleaned}")

        # FIND LICENSE PLATE PATTERN
        match = re.search(
            r'[A-Z0-9]{5,8}',
            cleaned
        )

        if match:
            return match.group(0)

        return None