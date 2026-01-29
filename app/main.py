from fastapi import FastAPI, UploadFile, File, HTTPException
from app.services.pdf_extractor import extract_text_from_pdf
from app.services.summarizer import SummarizerService
import uvicorn

app = FastAPI(
    title="DocuMind-AI",
    description="Intelligent API that reads large PDF documents and extracts the main summary.",
    version="1.0.0"
)

# Global variable to hold the service instance
summarizer_service = None

@app.on_event("startup")
async def startup_event():
    global summarizer_service
    # Initialize the model on startup so the first request isn't slow
    summarizer_service = SummarizerService()

@app.get("/")
def read_root():
    return {"message": "Welcome to DocuMind-AI. Go to /docs to use the API."}

@app.post("/summarize")
async def summarize_pdf(file: UploadFile = File(...)):
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="File must be a PDF")
    
    try:
        # Read file content
        file_bytes = await file.read()
        
        # 1. Extract Text
        text = extract_text_from_pdf(file_bytes)
        if not text.strip():
            return {"summary": ["Could not extract text from PDF (it might be empty or scanned images)."]}

        # 2. Summarize Text
        if summarizer_service:
            summary_points = summarizer_service.summarize_text(text)
        else:
            raise HTTPException(status_code=500, detail="Summarizer service not initialized")
        
        return {
            "filename": file.filename,
            "summary_points": summary_points
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
