from fastapi import APIRouter

from src.transcription.service import transcription_service

router = APIRouter()


@router.post("/transcribe")
async def transcribe_and_correct():
    return await transcription_service.process_fixed_audio()
