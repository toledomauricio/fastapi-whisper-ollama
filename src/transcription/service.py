import os
from pathlib import Path
from typing import BinaryIO

from faster_whisper import WhisperModel
import ollama

from src.config import settings
from src.exceptions import TranscriptionError, OllamaError
from src.transcription.constants import CORRECTION_PROMPT


class TranscriptionService:
    
    def __init__(self):
        self._whisper_model = None
    
    @property
    def whisper_model(self) -> WhisperModel:
        if self._whisper_model is None:
            self._whisper_model = WhisperModel(
                settings.WHISPER_MODEL,
                device=settings.WHISPER_DEVICE,
                compute_type=settings.WHISPER_COMPUTE_TYPE
            )
        return self._whisper_model
    
    async def transcribe_audio(self, audio_path: str) -> tuple[str, str]:
        try:
            segments, info = self.whisper_model.transcribe(audio_path)
            transcribed_text = " ".join([segment.text.strip() for segment in segments])
            
            return transcribed_text, info.language
        except Exception as e:
            raise TranscriptionError(f"Whisper transcription failed: {str(e)}")
    
    async def correct_text_with_ollama(self, text: str) -> str:
        try:
            prompt = CORRECTION_PROMPT.format(transcription=text)
            
            response = ollama.chat(
                model=settings.OLLAMA_MODEL,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                options={
                    "temperature": 0.7,
                    "num_predict": 200,
                }
            )
            
            corrected_text = response["message"]["content"].strip()
            return corrected_text
        except Exception as e:
            raise OllamaError(f"Ollama correction failed: {str(e)}")
    
    async def process_fixed_audio(self) -> dict[str, str]:
        audio_path = "input.mp3"
        
        if not os.path.exists(audio_path):
            raise TranscriptionError("input.mp3 file not found in project root")
        
        original_text, detected_language = await self.transcribe_audio(audio_path)
        corrected_text = await self.correct_text_with_ollama(original_text)
        
        return {
            "original_text": original_text,
            "corrected_text": corrected_text,
            "detected_language": detected_language
        }


transcription_service = TranscriptionService()
