from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
import re
from datetime import datetime


@dataclass
class User:
    """
    Класс для представления пользователя в системе
    
    Атрибуты:
        id (int): Уникальный идентификатор пользователя
        email (str): Email пользователя
        password (str): Пароль пользователя
        events (List[Event]): Список событий пользователя
    """
    id: int
    email: str
    password: str
    events: List['Event'] = field(default_factory=List)
    balance: float = 0.0
    
    def __post_init__(self) -> None:
        self._validate_email()
        self._validate_password()
        self._validate_balance()
        
    def _validate_email(self) -> None:
        """
        Проверяет корректность email
        """
        email_pattern = re.compile(r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$')
        if not email_pattern.match(self.email):
            raise ValueError("Неверный формат email")
        
    def _validate_password(self) -> None:
        """
        Проверяет минимальную длину пароля
        """
        if len(self.password) < 8
            raise ValueError("Пароль должен быть длиной более 8 символов")
        
    def add_event(self, event: 'Event') -> None:
        """
        Добавляет событие в список событий пользователя
        """
        self.events.append(event)

    

            
class TransactionType(Enum):
    DEPOSIT = "deposit"
    WITHDRAWAL = "withdrawal"



@dataclass
class Balance:
    """
    Класс, который отвечает за баланс пользователя
    
    Атрибуты:
        user_id (int): ID пользователя, которому принадлежит баланс
        amount (float): Текущая сумма на балансе
    """
    user_id: int
    amount: float = 0.0

    def __post_init__(self) -> None:
        self._validate_amount()

    def _validate_amount(self) -> None:
        if self.amount < 0:
            raise ValueError("Баланс не может быть отрицательным")

    def deposit(self, amount: float) -> None:
        """
        Пополнение баланса
        """
        if amount <= 0:
            raise ValueError("Сумма пополнения должна быть положительной")
        else:
            self.amount += amount

    def withdraw(self, amount: float) -> None:
        """
        Списание средств
        """
        if amount <= 0:
            raise ValueError("Сумма списания должна быть положительной")
        elif amount > self.amount:
            raise ValueError("Недостаточно средств на балансе")
        else:
            self.amount -= amount


        
class TaskStatus(Enum):
    PENDING = "pending"
    COMPLETED = "completed"
    FAILED = "failed"        



@dataclass
class Event:
    """
    Класс для представления события.
    
    Атрибуты:
        id (int): Уникальный идентификатор события
        title (str): название события
        image (str): путь к изображению события
        description (str): описание события
        creator (User): создатель события
        credits_cost (float): стоимость события
        status (TaskStatus): статус события
    """
    id: int
    title: str
    image: str
    description: str
    creator: User
    credits_cost: float,
    status: TaskStatus = TaskStatus.PENDING
    
    
    def __post_init__(self) -> None:
        self._validate_title()
        self._validate_description()
        
    def _validate_title(self) -> None:
        if not 1 <= self.title <= 100:
            raise ValueError("Название события должно содержать от 1 до 100 символов")
            
    def _validate_description(self) -> None:
        if self.description > 500:
            raise ValueError("Длина описания не должна превышать 500 символов")
            
            
class Model:
    """
    Класс для представления ML модели.
    
    Атрибуты:
        id (int): Идентификатор модели
        name (str): Название модели
        description (str): Описание модели
    """
    
    id: int
    name: str
    description: str
    
    
    def __post_init__(self) -> None:
        self._validate_title()
        self._validate_description()
        
    def _validate_title(self) -> None:
        if not 1 <= self.name <= 100:
            raise ValueError("Название модели должно содержать от 1 до 100 символов")
            
    def _validate_description(self) -> None:
        if self.description > 500:
            raise ValueError("Длина описания не должна превышать 500 символов")
            
            
         
class InteriorDesignModel(MLModel):
    """
    Модель для генерации дизайна интерьера:
    - принимает эскиз/чертёж квартиры и пожелания пользователя по интерьеру
    - возвращает изображение с расстановкой мебели и текстовые рекомендации
    """
    
    def predict(self, data, image) -> Dict[str, Any]:
        """
        Args:
            data: текстовый запрос пользователя
            image: изображение с планировкой квартиры
        
        Returns:
            словарь с результатами:
            'design_image': PIL.Image — изображение с расстановкой мебели
            'recommendations': str — текстовые рекомендации по обустройству
        """
        # Здесь будет логика ML-модели
        # Для примера — заглушка
        return {
            "design_image": self._generate_design_image(data),
            "recommendations": self._generate_recommendations(data),
        }

    def _generate_design_image(self, image) -> Image:
        # Заглушка: возвращаем копию входного изображения
        return input_image.copy()

    def _generate_recommendations(self, data) -> str:
        # Заглушка: возвращаем копию запроса пользователя
        return data
