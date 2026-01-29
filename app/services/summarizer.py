from transformers import pipeline

class SummarizerService:
    def __init__(self):
        # We use a distilled model for speed (approx 1/2 size of BART-large)
        # This helps in achieving the "fast" requirement.
        print("Loading summarization model...")
        self.summarizer = pipeline("summarization", model="sshleifer/distilbart-cnn-12-6")
        print("Model loaded.")

    def summarize_text(self, text: str) -> list[str]:
        """
        Summarizes the given text. 
        Uses a heuristic to select important chunks (Start, Middle, End) if the text is too long,
        to ensure performance meets the '10 seconds' goal for large documents.
        """
        # DistilBART limit is 1024 tokens. 
        # Approx 3000-4000 characters is a safe chunk size to avoid truncation warnings or errors.
        chunk_size = 3000
        chunks = [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]
        
        selected_chunks = chunks
        
        # Optimization: If document is very large (> 5 chunks, approx 15k chars), 
        # we process the first 2, the middle 1, and the last 2 chunks to get a comprehensive overview 
        # without processing 50+ pages linearly which would take minutes on CPU.
        if len(chunks) > 5:
             selected_chunks = chunks[:2] + [chunks[len(chunks)//2]] + chunks[-2:]
        
        summaries = []
        for chunk in selected_chunks:
            # Generate summary for this chunk
            # max_length=150 ensures concise bullet points
            try:
                result = self.summarizer(chunk, max_length=150, min_length=40, do_sample=False)
                summary_text = result[0]['summary_text']
                summaries.append(summary_text)
            except Exception as e:
                print(f"Error summarizing chunk: {e}")
                continue
            
        return summaries
