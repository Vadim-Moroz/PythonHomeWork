
from rest_framework import serializers

from apps.pizza.serialazers import PizzaSerializers
from apps.pizza_shops.models import PizzaShopModel


# Клас який валідує отримані дани та перетворює на дані для JSON-відповіді
class PizzaShopSerializers(serializers.ModelSerializer):
    # Визначає що дані(many=True визначає що взаємодіє з всіма об'єктами),
    # отримані з пов'язаної таблиці pizza лише для читання (read_only=True)
    pizzas=PizzaSerializers(many=True,read_only=True)
    class Meta:
        # model модель з якою працює серіалізатор
        model = PizzaShopModel
        # fields які поля які використовуються для операцій
        fields = ('id','name','pizzas')
        # Визначає глибину читання даних
        # depth = 1
