from paddleocr import PaddleOCR


if __name__ == "__main__":
    ocr = PaddleOCR(use_textline_orientation=True, lang="ch")
    result = ocr.predict("test.png")
    print("OCR结果:")
    print(result)
