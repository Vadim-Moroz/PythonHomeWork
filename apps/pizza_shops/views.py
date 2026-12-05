
from rest_framework import status
from rest_framework.generics import GenericAPIView, ListCreateAPIView
from rest_framework.response import Response

from apps.pizza.serialazers import PizzaSerializers
from apps.pizza_shops.models import PizzaShopModel
from apps.pizza_shops.serialazers import PizzaShopSerializers

# Create your views here.

# клас для отримання списку записів та створення нових записів
# ListCreateAPIView використовує ListModelMixin та CreateModelMixin
class PizzaShopListCreateView(ListCreateAPIView):
    # визначає клас серіалізатора для валідації
    # generics дозволяє не створювати вручну для кожного HTTP-запиту серіалізатор
    serializer_class = PizzaShopSerializers
    # Формує Queryset для отримання всіх записів
    # Виконує запит до бази даних лише тоді коли це потрібно
    queryset = PizzaShopModel.objects.all()

# клас для додавання піци до відповідної піцерії
# GenericAPIView додає готові механізми роботи з queryset, серіалізаторами та пошуком об'єктів у базі даних
# для реалізації CRUD-операції використовує відповідні mixins
class PizzaShopAddPizzaView(GenericAPIView):
    # Формує Queryset для отримання всіх записів
    # Виконує запит до бази даних лише тоді коли це потрібно
    queryset = PizzaShopModel.objects.all()

    # створює записи та додає в базу даних
    def post(self, *args, **kwargs):
        # отримує об'єкти з queryset за pk переданим через URL
        pizza_shop = self.get_object()
        # Отримує нові дані з HTTP-запиту
        data=self.request.data
        # створює серіалізатора PizzaSerializers з новими переданими користувачем даними (data)
        serializer=PizzaSerializers(data=data)
        # валідує дані або генерує помилку якщо дані не пройшли валідацію
        serializer.is_valid(raise_exception=True)
        # зберігає запис для відповідної піцерії
        serializer.save(pizza_shop=pizza_shop)
        # створює серіалізатора PizzaShopSerializers з оновленими даними
        shop_serializer=PizzaShopSerializers(pizza_shop)
        # повертає відповідь зі статусом 201
        return Response(shop_serializer.data, status=status.HTTP_201_CREATED)