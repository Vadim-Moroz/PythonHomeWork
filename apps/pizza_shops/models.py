from django.db import models

# Create your models here.

# Створює модель піцерії, успадковує models.Model для роботи з базою даних
class PizzaShopModel(models.Model):
    # Задає назву таблиці
    class Meta:
        db_table = 'pizza_shops'
        # Текстове поле максимальний розмір 100
    name = models.CharField(max_length=100)