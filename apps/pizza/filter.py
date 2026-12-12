from django_filters import rest_framework as filters


# Створює клас фільтрації, який успадковується від FilterSet
class PizzaFilter(filters.FilterSet):

    lt_id = filters.NumberFilter(field_name='id', lookup_expr='lt')
    gt_id = filters.NumberFilter(field_name='id', lookup_expr='gt')
    eq_id = filters.NumberFilter(field_name='id')

    # Фільтрує піци, ціна яких менша за передане значення
    lt_price = filters.NumberFilter(field_name='price', lookup_expr='lt')
    # Фільтрує піци, ціна яких більша за передане значення
    gt_price = filters.NumberFilter(field_name='price', lookup_expr='gt')
    # Фільтрує піци, ціна яких дорівнює за передане значення
    eq_price = filters.NumberFilter(field_name='price')

    lt_size = filters.NumberFilter(field_name='size', lookup_expr='lt')
    gt_size = filters.NumberFilter(field_name='size', lookup_expr='gt')
    eq_size = filters.NumberFilter(field_name='size')

    lt_shop_id = filters.NumberFilter(field_name='pizza_shops_id', lookup_expr='lt')
    gt_shop_id = filters.NumberFilter(field_name='pizza_shops_id', lookup_expr='gt')
    eq_shop_id = filters.NumberFilter(field_name='pizza_shops_id')

    # Дозволяє сортувати записи за вказаними полями моделі у порядку зростання (ASC) або спадання (DESC)
    order=filters.OrderingFilter(
        # Визначає перелік полів, за якими доступне сортування
        fields={
            'id',
            'name',
            'price',
            'size',
            'created_at',
            'updated_at',
            'pizza_shops_id',
        }
    )
    # Фільтрує піци, назва яких починається з зазначеного тексту
    name_start = filters.CharFilter(field_name='name', lookup_expr='startswith')
    # Фільтрує піци, назва яких закінчується зазначеним текстом
    name_end = filters.CharFilter(field_name='name', lookup_expr='endswith')
    # Фільтрує піци, назва яких містить зазначений текст
    name_contains = filters.CharFilter(field_name='name', lookup_expr='contains')