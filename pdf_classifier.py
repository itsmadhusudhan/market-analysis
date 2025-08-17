import fitz  # PyMuPDF
import pdfplumber
import pytesseract
from PIL import Image
import io
import re
import base64
import json

def classify_page(page, text_threshold=50, box_threshold=20, short_block_ratio=0.5):
    text = page.get_text("text").strip()
    blocks = page.get_text("blocks")
    num_blocks = len(blocks)

    # 1. If no text or very little text -> vision
    if len(text) < text_threshold:
        return "vision"

    # 2. If too many blocks (fragmented layout)
    if num_blocks > box_threshold:
        return "vision"

    # 3. If average words per block are small -> likely slide with bullets
    words_per_block = [len(b[4].split()) for b in blocks if b[4].strip()]
    if words_per_block and (sum(w <= 5 for w in words_per_block) / len(words_per_block)) > short_block_ratio:
        return "vision"

    # 4. Keyword routing
    keywords = ["highlights", "at a glance", "overview", "summary", 
                "performance", "revenue", "ebitda", "profit", "break-up"]
    if any(re.search(rf"\b{kw}\b", text.lower()) for kw in keywords):
        return "vision"

    return "text"


def extract_text_page(page):
    """Use pdfplumber/freetext extraction."""
    return page.get_text("text").strip()


def extract_vision_page(page):
    """Convert to image + OCR (could be replaced with Vision LLM)."""
    pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))  # higher DPI
    img_bytes = pix.tobytes("png")
    img = Image.open(io.BytesIO(img_bytes))
    text = pytesseract.image_to_string(img)
    # Optimize PNG (lossless)
    buf = io.BytesIO()
    img.save(buf, format="PNG", optimize=True)
    img_b64 = base64.b64encode(buf.getvalue()).decode("utf-8")
    return {
        "text": text.strip(),
        "image_base64": img_b64
    }


def process_pdf(file_path):
    results = []
    doc = fitz.open(file_path)

    for i, page in enumerate(doc, start=1):
        mode = classify_page(page)
        if mode == "text":
            content = extract_text_page(page)
        else:
            content = extract_vision_page(page)

        results.append({
            "page": i,
            "mode": mode,
            "content": content
        })

    return results


if __name__ == "__main__":
    pdf_path = "./docs/IPL-financial-results.pdf"

    # import re
    # regex = r"statement of unaudited (standalone|consolidated) financial results"
    # pattern = re.compile(regex, re.IGNORECASE)

    # with pdfplumber.open(pdf_path) as pdf:
    #     first_page = pdf.pages[5]
    #     matches = first_page.search(pattern=pattern)


    data = process_pdf(pdf_path)
    for page_data in data:
        print(f"Page {page_data['page']} ({page_data['mode']})...")
        if page_data["mode"] == "vision":
            text_lower = page_data["content"]["text"].lower()
            if (
                "statement of unaudited consolidated financial results" in text_lower or
                "statement of unaudited standalone financial results" in text_lower
            ):
                img_b64 = page_data["content"]["image_base64"]
                img_bytes = base64.b64decode(img_b64)
                with open(f"page_{page_data['page']}.png", "wb") as img_file:
                    img_file.write(img_bytes)
    with open("pages.json", "w") as f:
        json.dump(data, f, indent=2)
