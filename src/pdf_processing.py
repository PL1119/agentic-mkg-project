import json
from pathlib import Path
from typing import Dict, List

import fitz
from tqdm import tqdm

try:
    from .config import PAPERS_DIR, TEXT_DIR, IMAGE_DIR, PAGE_IMAGE_DPI, MAX_PAGES_PER_PAPER
except ImportError:
    from config import PAPERS_DIR, TEXT_DIR, IMAGE_DIR, PAGE_IMAGE_DPI, MAX_PAGES_PER_PAPER


def discover_papers() -> List[Path]:
    papers = sorted(PAPERS_DIR.glob("*.pdf"))
    if not papers:
        raise FileNotFoundError(f"No PDF files found in {PAPERS_DIR}")
    return papers


def extract_text_and_images_from_pdf(pdf_path: Path, paper_id: str) -> Dict:
    doc = fitz.open(pdf_path)
    pages = []

    page_count = len(doc)
    if MAX_PAGES_PER_PAPER is not None:
        page_count = min(page_count, MAX_PAGES_PER_PAPER)

    paper_image_dir = IMAGE_DIR / paper_id
    paper_image_dir.mkdir(parents=True, exist_ok=True)

    zoom = PAGE_IMAGE_DPI / 72
    matrix = fitz.Matrix(zoom, zoom)

    for i in range(page_count):
        page = doc[i]
        page_num = i + 1

        text = page.get_text("text")

        image_path = paper_image_dir / f"page_{page_num:03d}.png"
        pix = page.get_pixmap(matrix=matrix)
        pix.save(image_path)

        pages.append(
            {
                "paper_id": paper_id,
                "file_name": pdf_path.name,
                "page": page_num,
                "text": text,
                "image_path": str(image_path),
            }
        )

    doc.close()

    return {
        "paper_id": paper_id,
        "file_name": pdf_path.name,
        "pages": pages,
    }


def process_all_papers() -> List[Dict]:
    papers = discover_papers()
    all_papers = []

    for i, pdf_path in enumerate(tqdm(papers, desc="Processing PDFs"), start=1):
        paper_id = f"paper_{i:02d}"
        paper_data = extract_text_and_images_from_pdf(pdf_path, paper_id)
        all_papers.append(paper_data)

    out_path = TEXT_DIR / "papers_text_and_images.json"
    out_path.write_text(json.dumps(all_papers, indent=2), encoding="utf-8")

    print(f"Processed papers: {len(all_papers)}")
    print(f"Saved: {out_path}")

    return all_papers


if __name__ == "__main__":
    process_all_papers()
