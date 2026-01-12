from src.domain.interfaces import BaseModel
from src.domain.entities import InputData, PredictionResult

class PredictionService:
    """Сервис (Use Case) для выполнения предсказаний."""

    def __init__(self, model: BaseModel):
        # Инъекция зависимости: сервис зависит от абстракции, а не от реализации
        self.model = model

    def run(self, raw_content: str) -> PredictionResult:
        """Бизнес-логика обработки запроса."""
        # Здесь может быть предобработка данных
        data = InputData(content=raw_content)
        return self.model.predict(data)