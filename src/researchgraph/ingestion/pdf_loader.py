from dataclasses import dataclass
from pathlib import Path

#import fitz # PyMuPDF
import pymupdf

@dataclass
class Page:
    number: int # 1 - based, matches what we see in the PDF viewer
    text: str

@dataclass
class ParsedDocument:
    doc_id: str
    title: str
    path: str
    pages: list[Page]
    
def load_pdf(path: str | Path) -> ParsedDocument:
    path = Path(path)
    with pymupdf.open(path) as pdf:
        pages = [Page(number=i + 1, text=p.get_text()) for i, p in enumerate(pdf.pages())]
        title = (pdf.metadata or {}).get("title") or path.stem
    
    return ParsedDocument(doc_id = path.stem, title = title, path = str(path), pages = pages)