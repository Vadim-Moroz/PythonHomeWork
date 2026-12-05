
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
        # Використання всіх полів моделі
        # fields = '__all__'

    # Нижче наведено альтернативний варіант реалізації
    # через звичайний serializers.Serializer, у якому поля та методи create і update потрібно писати вручну

    # read_only=True означає, що поле доступне лише для читання і не може бути змінене через вхідні дані
    # Поле ідентифікатора
    # id = serializers.IntegerField(read_only=True)
    # Текстове поле з максимальним розміром 20
    # name = serializers.CharField(max_length=20)
    # Цілочисельне поле
    # size = serializers.IntegerField()
    # Дробове числове поле
    # price = serializers.FloatField()
    # Поле дати та часу створення об'єкта
    # created_at = serializers.DateTimeField(read_only=True)
    # Поле дати та часу зміни об'єкта
    # updated_at = serializers.DateTimeField(read_only=True)

    # Метод для створення об'єкта при валідних даних
    # validated_data містить нові валідовані дані
    # def create(self, validated_data):
            # Повертає створений об'єкт
            # **validated_data розпаковує dict з валідованими даними
    #     return PizzaModel.objects.create(**validated_data)

    # Метод для оновлення існуючого об'єкта при валідних даних
    # def update(self, instance, validated_data:dict):
            # проходить через валідовані дані те витягає ключ та значення
    #     for k,v in validated_data.items():
                # Записує нові зміни v для поля k об'єкта instance
    #         setattr(instance, k, v)
            # Зберігає зроблені зміни
    #     instance.save()
            # Повертає оновлений об'єкт
    #     return instance