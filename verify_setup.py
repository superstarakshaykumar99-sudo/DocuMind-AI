import sys
import os

# Add the project directory to sys.path
sys.path.append(os.getcwd())

print("Attempting to import app.main...")
try:
    from app.main import app
    print("SUCCESS: app.main imported.")
except Exception as e:
    print(f"FAILED to import app.main: {e}")
    sys.exit(1)

print("Attempting to initialize SummarizerService (this triggers model download/load)...")
try:
    from app.services.summarizer import SummarizerService
    service = SummarizerService()
    print("SUCCESS: SummarizerService initialized and model loaded.")
except Exception as e:
    print(f"FAILED to initialize SummarizerService: {e}")
    sys.exit(1)

print("Verification complete! The app is ready to run.")
