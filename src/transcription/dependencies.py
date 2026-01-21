from pathlib import Path

from fastapi import UploadFile

from src.exceptions import InvalidAudioFile
from src.transcription.constants import ALLOWED_AUDIO_EXTENSIONS, MAX_AUDIO_FILE_SIZE
from src.transcription.exceptions import AudioTooLarge, UnsupportedAudioFormat


async def valid_audio_file(file: UploadFile) -> UploadFile:
    if not file.filename:
        raise InvalidAudioFile("Filename is required")
    
    extension = Path(file.filename).suffix.lower()
    if extension not in ALLOWED_AUDIO_EXTENSIONS:
        raise UnsupportedAudioFormat(extension)
    
    file.file.seek(0, 2)
    file_size = file.file.tell()
    file.file.seek(0)
    
    if file_size > MAX_AUDIO_FILE_SIZE:
        raise AudioTooLarge()
    
    return file
