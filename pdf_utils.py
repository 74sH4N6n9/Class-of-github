from pypdf import PdfReader

def extract_chunks_from_pdf(pdf_file, chunk_size=800, chunk_overlap=100):
    """Extracts text from a PDF file and splits it into overlapping chunks with page metadata."""
    reader = PdfReader(pdf_file)
    chunks = []
    
    for page_num, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        if not text.strip():
            continue
            
        # Break page text into overlapping windows
        start = 0
        while start < len(text):
            end = start + chunk_size
            chunk_text = text[start:end]
            chunks.append({
                "page": page_num,
                "text": chunk_text
            })
            start += (chunk_size - chunk_overlap)
            
    return chunks

def find_relevant_chunks(query, chunks, top_k=3):
    """Simple keyword/overlap search to find top matching chunks for a question."""
    query_words = set(query.lower().split())
    scored_chunks = []
    
    for chunk in chunks:
        chunk_words = set(chunk["text"].lower().split())
        score = len(query_words.intersection(chunk_words))
        scored_chunks.append((score, chunk))
        
    # Sort by highest keyword match
    scored_chunks.sort(key=lambda x: x[0], reverse=True)
    return [chunk for score, chunk in scored_chunks[:top_k]]
# Add this at the bottom of pdf_utils.py to test it:
if __name__ == "__main__":
    print("pdf_utils.py loaded successfully with no errors!")