from django.urls import path

from apps.pizza_shops.views import PizzaShopAddPizzaView, PizzaShopListCreateView

# Шляхи які використовуються для надсилання HTTP-запитів
urlpatterns = [
    # Запити для класу PizzaShopListCreateView
    # path визначає частиу маршруту, яка доповнює шлях префіксом pizzas з головного urls.py
    path('',PizzaShopListCreateView.as_view()),
    # Запити для класу PizzaShopAddPizzaView з використанням ідентифікатора
    # path визначає частиу маршруту, яка доповнює шлях префіксом pizzas з головного urls.py
    # int тип параметра
    # pk використовується в методах для пошуку об'єкта що має таки ідентифікатор
    # pizzas в кінці маршруту вказує на взаємодію з піцами відповідної піцерії
    # as_view використовується для перетворення класу представлення на функцію
    path('/<int:pk>/pizzas',PizzaShopAddPizzaView.as_view()),
]