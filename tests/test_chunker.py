from researchgraph.ingestion.chunker import chunk_document
from researchgraph.ingestion.pdf_loader import Page, ParsedDocument


def make_doc(*page_texts):
    pages = [Page(number=i + 1, text=t) for i, t in enumerate(page_texts)]
    return ParsedDocument(doc_id="d", title="t", path="d.pdf", pages=pages)


def test_short_page_gives_one_chunk():
    chunks = chunk_document(make_doc("hello   world\nagain"), size=10, overlap=2)
    assert len(chunks) == 1
    assert chunks[0].text == "hello world again"


def test_chunks_respect_size_and_overlap():
    text = " ".join(f"w{i}" for i in range(25))
    chunks = chunk_document(make_doc(text), size=10, overlap=3)
    assert all(len(c.text.split()) <= 10 for c in chunks)
    first, second = chunks[0].text.split(), chunks[1].text.split()
    assert first[-3:] == second[:3]


def test_page_numbers_and_ids():
    chunks = chunk_document(make_doc("a b c", "d e f"), size=10, overlap=2)
    assert [c.page for c in chunks] == [1, 2]
    assert chunks[1].chunk_id == "d:p2:c0"