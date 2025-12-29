from fastapi import APIRouter, HTTPException, UploadFile, File, Depends, Header
from pydantic import BaseModel
from typing import Optional
from supabase import Client
from routers.auth import get_supabase
from services.ocr_service import extract_text_from_submission
import base64

router = APIRouter()

class FileUploadResponse(BaseModel):
    file_url: str
    file_name: str
    file_type: str


class OCRTestResponse(BaseModel):
    submission_id: str
    extracted_text: str
    length: int

@router.post("/upload", response_model=FileUploadResponse)
async def upload_file(
    file: UploadFile = File(...),
    authorization: str = Header(None),
    supabase: Client = Depends(get_supabase)
):
    try:
        if not authorization:
            raise HTTPException(status_code=401, detail="Authorization header required")

        contents = await file.read()

        file_path = f"uploads/{file.filename}"

        result = supabase.storage.from_("taai-files").upload(file_path, contents)

        public_url = supabase.storage.from_("taai-files").get_public_url(file_path)

        return FileUploadResponse(
            file_url=public_url,
            file_name=file.filename,
            file_type=file.content_type or "application/octet-stream"
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/ocr/test/{submission_id}", response_model=OCRTestResponse)
async def test_ocr(
    submission_id: str,
    authorization: str = Header(None),
    supabase: Client = Depends(get_supabase)
):
    """Test OCR extraction on a submission. Useful for debugging."""
    try:
        if not authorization:
            raise HTTPException(status_code=401, detail="Authorization header required")

        # Fetch submission
        res = supabase.table("submissions").select("*").eq("id", submission_id).maybeSingle().execute()
        submission = res.data

        if not submission:
            raise HTTPException(status_code=404, detail="Submission not found")

        # Extract text
        extracted_text = await extract_text_from_submission(supabase, submission)

        return OCRTestResponse(
            submission_id=submission_id,
            extracted_text=extracted_text,
            length=len(extracted_text)
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
