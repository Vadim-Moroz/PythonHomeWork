from django.db import models

from apps.core.models import BaseModel
from apps.pizza_shops.models import PizzaShopModel


# Модель продукту що наслідує абстрактний клас BaseModel
class PizzaModel(BaseModel):
    # Задає назву таблиці
    class Meta:
        db_table = 'pizza'
    # Назва продукту максимальна довжина якої 20 символів
    name = models.CharField(max_length=20)
    # Розмір продукту
    size = models.IntegerField()
    # Ціна продукту
    price = models.FloatField()

    # Створює зв'язок між таблицями
    # ForeignKey створює зв'язок багато-до-одного
    # PizzaShopModel визначає модель, з якою створюється зв'язок
    # on_delete=models.CASCADE видаляє об'єкти таблиці pizza пов'язаних з об'єктом pizza_shops котрий був видалений
    # related_name дозволяє отримувати всі піци пов'язані з відповідною піцерією таблиці pizza_shops
    pizza_shop = models.ForeignKey(PizzaShopModel, on_delete=models.CASCADE, related_name='pizzas')
