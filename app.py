from fastapi import FastAPI, UploadFile, File
import os
import shutil

from pdf_parser import extract_text_from_pdf

app = FastAPI()

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.get("/")
def home():
    return {"message": "AI Due Diligence Copilot API Running"}


@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    try:
        if not file.filename.endswith(".pdf"):
            return {"error": "Only PDF files are allowed."}

        file_path = os.path.join(UPLOAD_FOLDER, file.filename)

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        pdf_pages = extract_text_from_pdf(file_path)

        return {
            "filename": file.filename,
            "total_pages": len(pdf_pages),
            "pages": pdf_pages
        }

    except Exception as e:
        return {
            "error": str(e)
        }