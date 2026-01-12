from pydantic import BaseModel as PydanticBaseModel

class InputData(PydanticBaseModel):
    """Модель входных данных для предсказания."""
    content: str

class PredictionResult(PydanticBaseModel):
    """Модель результата предсказания."""
    result: str
    confidence: float