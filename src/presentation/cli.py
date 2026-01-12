from src.infrastructure.models import MockModel
from src.application.services import PredictionService

def main():
    # Сборка зависимостей (Composition Root)
    model = MockModel()
    service = PredictionService(model)

    # Имитация ввода пользователя
    user_input = "Hello Clean Architecture"
    result = service.run(user_input)
    
    print(f"Input: {user_input}")
    print(f"Output: {result}")

if __name__ == "__main__":
    main()