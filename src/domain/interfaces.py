from abc import ABC, abstractmethod
from src.domain.entities import InputData, PredictionResult

class BaseModel(ABC):
    """Абстрактный интерфейс модели ИИ."""
    
    @abstractmethod
    def predict(self, data: InputData) -> PredictionResult:
        """Метод для выполнения предсказания."""
        pass