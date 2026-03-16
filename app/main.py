from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse
from app.extraction_pipeline import extract_legal_data
from app.utils import extract_text_from_pdf, extract_text_from_docx, extract_text_from_image
import mimetypes

app = FastAPI(title="AI Legal Document Extractor")

@app.post("/extract/")
async def extract_document(file: UploadFile = File(...)):
    try:
        content = await file.read()
        mime_type, _ = mimetypes.guess_type(file.filename)

        if mime_type == "application/pdf":
            text = extract_text_from_pdf(content)
        elif mime_type in ["application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                           "application/msword"]:
            text = extract_text_from_docx(content)
        elif mime_type and mime_type.startswith("image/"):
            text = extract_text_from_image(content)
        else:
            text = content.decode('utf-8', errors='ignore')

        result = extract_legal_data(text)
        return JSONResponse(content=result)
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})