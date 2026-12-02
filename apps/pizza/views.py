from typing import Any

from django.db.models import Q, Min, Max, Count, QuerySet
from rest_framework import status
from rest_framework.request import Request
from rest_framework.response import Response
# from rest_framework.views import APIView
from rest_framework.generics import GenericAPIView, ListCreateAPIView, RetrieveDestroyAPIView

from apps import pizza
from apps.pizza.filter import filter_pizza
from apps.pizza.serialazers import PizzaSerializers
from apps.pizza.models import PizzaModel
from rest_framework.mixins import ListModelMixin,RetrieveModelMixin,CreateModelMixin,UpdateModelMixin,DestroyModelMixin

# клас для отримання списку записів та створення нових записів
class PizzaListCreateView(ListCreateAPIView):
    serializer_class = PizzaSerializers

    # метод отримання записів з бази даних
    def get_queryset(self):
        # отримує записи
        request:Request=self.request
        # фільтрує за допомогою метода filter_pizza та повертає записи
        return filter_pizza(request.query_params)

# клас для отримання, оновлення та видалення запису за ідентифікатором
class PizzaRetrieveUpdateDestroyView(RetrieveDestroyAPIView):
    # отримує дані з бази даних
    queryset=PizzaModel.objects.all()
    # визначає клас серіалізатора
    serializer_class = PizzaSerializers
    # визначає які методи доступні в цьому класі
    http_method_names = ['get','post','put','delete']