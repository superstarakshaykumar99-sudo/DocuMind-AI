# 📑 DocuMind-AI: Smart PDF Summarizer

DocuMind-AI ek intelligent AI application hai jo bade aur boring PDF documents (Research Papers, Business Reports, etc.) ko instantly scan karke unki ek smart summary generate karta hai.

🚀 **Live Demo:** [DocuMind-AI on Hugging Face](https://huggingface.co/spaces/superstarakshaykumar99-sudo/DocuMind-AI)

---

## 🌟 Key Features
- **Transformer Powered:** Uses Facebook's **BART-Large-CNN** model for high-quality text understanding.
- **Easy Upload:** Drag and drop interface built with **Gradio**.
- **Fast Extraction:** Optimized PDF text extraction using **PyPDF2**.
- **Dual Support:** Local development supported via **FastAPI** & Cloud deployment via **Hugging Face**.

## 🛠 Tech Stack
- **Language:** Python 3.13
- **AI Engine:** Hugging Face Transformers & PyTorch
- **UI Framework:** Gradio
- **Backend (Local):** FastAPI (Uvicorn)
- **Deployment:** Hugging Face Spaces

## 🏗 How It Works
1. **PDF Parsing:** Tool uploaded PDF se raw text extract karta hai.
2. **Preprocessing:** Text ko small chunks mein break kiya jata hai (Max 3000 chars for efficiency).
3. **Model Inference:** BART model deep learning ka use karke main points identify karta hai.
4. **Result:** AI summary instantly frontend par display ho jati hai.

## 🚀 Local Installation

Agar aap ise apne machine par run karna chahte hain:

1. **Clone the Repo:**
   ```bash
   git clone [https://github.com/superstarakshaykumar99-sudo/DocuMind-AI.git](https://github.com/superstarakshaykumar99-sudo/DocuMind-AI.git)
   cd DocuMind-AI
