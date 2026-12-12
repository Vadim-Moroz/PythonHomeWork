from django.urls import path

from apps.pizza.views import PizzaListCreateView, PizzaRetrieveUpdateDestroyView

# Шляхи які використовуються для надсилання HTTP-запитів
urlpatterns = [
    # Запити для класу PizzaListCreateView
    # path визначає частину маршруту, яка доповнює шлях префіксом pizzas з головного urls.py
    path('',PizzaListCreateView.as_view()),

    # Запити для класу PizzaRetrieveUpdateDestroyView з використанням ідентифікатора
    # path визначає частину маршруту, яка доповнює шлях префіксом pizzas з головного urls.py
    # int тип параметра
    # pk використовується в методах для пошуку об'єкта що має таки ідентифікатор
    # as_view використовується для перетворення класу представлення на функцію
    path('/<int:pk>',PizzaRetrieveUpdateDestroyView.as_view()),
]