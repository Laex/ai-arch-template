from src.domain.interfaces import BaseModel
from src.domain.entities import InputData, PredictionResult

class MockModel(BaseModel):
    """Заглушка модели (Infrastructure слой)."""

    def predict(self, data: InputData) -> PredictionResult:
        # Имитация работы модели (Mock)
        return PredictionResult(
            result=f"Processed: {data.content}",
            confidence=0.95
        )