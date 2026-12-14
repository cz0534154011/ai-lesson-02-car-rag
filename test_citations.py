"""Manual check of verify_citations, without a model and without internet."""
from rag.answer import Answer, Citation, verify_citations
from rag.chunking import Chunk

chunk = Chunk(
    id="test#1",
    doc_id="test",
    text="אחריות › תנאים\nהאחריות על הרכב\nהיא 7 שנים.",
    meta={},
)

answer = Answer(answer="", insufficient_context=False, citations=[
    Citation(chunk_id="test#1", quote="האחריות על הרכב היא 7 שנים."),  # valid (crosses a line break)
    Citation(chunk_id="test#9", quote="היא 7 שנים."),                  # chunk that was not sent
    Citation(chunk_id="test#1", quote="היא 5 שנים."),                  # wrong text
])

for c in verify_citations(answer, [chunk]):
    print("פסול:", c.chunk_id, "|", c.quote)
