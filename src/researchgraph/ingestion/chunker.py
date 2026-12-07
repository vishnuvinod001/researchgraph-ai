import re
from dataclasses import dataclass

from researchgraph.ingestion.pdf_loader import ParsedDocument

@dataclass
class Chunk:
    chunk_id: str # e.g. "attention:p3:c1", stable and readable
    doc_id: str
    page: int
    text: str
    

def chunk_document(doc: ParsedDocument, size: int = 180, overlap: int = 40) -> list[Chunk]:
    """Split each page into overlapping word windows."""
    
    if overlap >= size:
        raise ValueError("overlap must be smaller than size")
    
    step = size - overlap
    chunks: list[Chunk] = []
    
    for page in doc.pages:
        words = re.sub(r"\s+", " ", page.text).split()
        for n, start in enumerate(range(0, len(words), step)):
            window = words[start: start + size]
            chunks.append(
                Chunk(
                    chunk_id = f"{doc.doc_id}:p{page.number}:c{n}",
                    doc_id = doc.doc_id,
                    page=page.number,
                    text = " ".join(window),
                )
            )
            
            if start + size >= len(words): # Window reached the end of the page
                break
    return chunks