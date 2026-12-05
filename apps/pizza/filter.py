from django.db.models import QuerySet
from django.db.models import QuerySet
from django.http import QueryDict
from rest_framework.exceptions import ValidationError

from apps.pizza.models import PizzaModel

# Фільтрує записи за HTTP-запитом
# QuerySet представляє набір записів із бази даних
def filter_pizza(query:QueryDict)->QuerySet:
    # Виконує запит до бази даних лише тоді коли це потрібно
    qs=PizzaModel.objects.all()
    # Перебирає ключі та значення параметрів запиту
    for k,v in query.items():
        # Визначає який тип фільтрації треба виконати
        match k:
            case "price_gt":
                # Фільтрує за ціною більше зазначеної
                qs=qs.filter(price__gt=v)
            case "price_lt":
                # Фільтрує за ціною менше зазначеної
                qs=qs.filter(price__lt=v)
            case _:
                # Генерує помилку у випадку відсутності доступної фільтрації
                raise ValidationError(f"Pizza {k} is not valid")
    # Повертає відфільтрований масив даних
    return qs
