from fastapi import HTTPException, status


class TranscriptionError(HTTPException):
    def __init__(self, detail: str = "Error during audio transcription"):
        super().__init__(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=detail
        )


class OllamaError(HTTPException):
    def __init__(self, detail: str = "Error calling Ollama service"):
        super().__init__(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=detail
        )


class InvalidAudioFile(HTTPException):
    def __init__(self, detail: str = "Invalid audio file"):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=detail
        )
