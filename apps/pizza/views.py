from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.request import Request

from apps.pizza.filter import filter_pizza
from apps.pizza.models import PizzaModel
from apps.pizza.serialazers import PizzaSerializers


# клас для отримання списку записів та створення нових записів
class PizzaListCreateView(ListCreateAPIView):


    # Формує Queryset для отримання всіх записів
    # Виконує запит до бази даних лише тоді коли це потрібно
    # queryset = PizzaModel.objects.all()
    # визначає клас серіалізатора для валідації
    # generics дозволяє не створювати вручну для кожного HTTP-запиту серіалізатор
    serializer_class = PizzaSerializers


    # метод отримання записів з бази даних
    # дозволяє динамічно змінювати умови отримання записів
    def get_queryset(self):
        # отримує об'єкт поточного HTTP-запиту
        request: Request = self.request
        # фільтрує за допомогою метода filter_pizza та повертає записи
        return filter_pizza(request.query_params)

# клас для отримання, оновлення та видалення запису за ідентифікатором
# RetrieveUpdateDestroyAPIView використовує RetrieveModelMixin, UpdateModelMixin та DestroyModelMixin
# Метод get_object() із GenericAPIView шукає об'єкт за pk, якщо об'єкт не знайдено, DRF повертає HTTP 404
# RetrieveModelMixin отримує об'єкт та повертає HTTP 200
# UpdateModelMixin викликає серіалізатор, валідує дані, оновлює об'єкт та повертає HTTP 200
# DestroyModelMixin видаляє об'єкт та повертає HTTP 204
class PizzaRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
    # формує лінивий QuerySet, який містить умови отримання записів
    queryset=PizzaModel.objects.all()
    # визначає клас серіалізатора
    serializer_class = PizzaSerializers
    # визначає дозволені HTTP-методи для цього класу
    # GET отримує запис, PUT повністю оновлює запис,
    # PATCH частково оновлює запис, DELETE видаляє запис
    http_method_names = ['get', 'put', 'patch', 'delete']