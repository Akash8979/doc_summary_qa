import os
from fastapi import UploadFile, File
import shutil
from fastapi import APIRouter
from pydantic import BaseModel
from app.ask import ask_question
from app.rag_pipeline import process_pdf


class QuestionRequest(BaseModel):
    question: str

router = APIRouter(
    prefix="/rag",
    tags=["routes"]
)

upload_dir = "uploads"
@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    os.makedirs(upload_dir, exist_ok=True)
    file_location = os.path.join(upload_dir, F"{file.filename}")

    with open(file_location, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Process PDF into LangChain vector store
    process_pdf(file_location)    

    return {"message": "File uploaded", "filename": file_location}


@router.post("/ask", status_code=200)
async def ask(request: QuestionRequest):
    question = request.question
    return ask_question(question)