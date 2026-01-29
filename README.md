# DocuMind-AI

DocuMind-AI is an intelligent API that reads large PDF documents (e.g., Research Papers, Business Reports) and generates a concise summary of the most important points using AI.

## Features
- **FastAPI Interface**: Swagger UI integration for easy testing.
- **Smart PDF Reading**: Uses `PyMuPDF` to extract text efficiently.
- **AI Summarization**: Uses Hugging Face Transformers (`distilbart-cnn-12-6`) to generate bullet-point summaries.
- **Performance Optimized**: Implements smart chunking to process large documents (50+ pages) quickly.

## Requirements
- Python 3.8+
- Dependencies listed in `requirements.txt`

## Installation

1.  **Clone or navigate to the project directory:**
    ```bash
    cd DocuMind-AI
    ```

2.  **Create a virtual environment (optional but recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
    *Note: The first time you run this, it will download PyTorch and Transformers models which might take some time.*

## Usage

1.  **Start the Server:**
    ```bash
    uvicorn app.main:app --reload
    ```

2.  **Open the Swagger UI:**
    Go to [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) in your browser.

3.  **Test the API:**
    - Click on the `POST /summarize` endpoint.
    - Click **Try it out**.
    - Upload a PDF file.
    - Click **Execute**.
    - You will receive a JSON response with the file name and a list of summary points.

## Project Structure
- `app/main.py`: The entry point for the FastAPI application.
- `app/services/pdf_extractor.py`: Handles reading PDF files.
- `app/services/summarizer.py`: Handles AI model loading and text summarization logic.
