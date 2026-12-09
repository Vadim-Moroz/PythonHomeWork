
from rest_framework import serializers

from apps.pizza.models import PizzaModel


# Клас який валідує отримані дани та перетворює на дані для JSON-відповіді
# ModelSerializer автоматично створює поля та методи create і update
class PizzaSerializers(serializers.ModelSerializer):
    # Визначає модель та поля які має ця модель
    # Також виконує всі методи: створення, оновлення і тд без необхідності їх написання
    class Meta:
        # model модель з якою працює серіалізатор
        model = PizzaModel
        # fields які поля які використовуються для операцій
        fields = ('id','name','size','price','created_at','updated_at')