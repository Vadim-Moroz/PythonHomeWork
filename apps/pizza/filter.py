from django_filters import rest_framework as filters

# Створює клас фільтрації, який успадковується від FilterSet
class PizzaFilter(filters.FilterSet):
    # Фільтрує піци, ціна яких менша за передане значення
    lt = filters.NumberFilter(field_name='price', lookup_expr='lt')
    # Фільтрує піци, ціна яких більша за передане значення
    gt = filters.NumberFilter(field_name='price', lookup_expr='gt')
    # Фільтрує піци, ціна яких дорівнює за передане значення
    eq = filters.NumberFilter(field_name='price', lookup_expr='eq')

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
        }
    )
    # Фільтрує піци, назва яких починається з зазначеного тексту
    name_start = filters.CharFilter(field_name='name', lookup_expr='startswith')
    # Фільтрує піци, назва яких закінчується зазначеним текстом
    name_end = filters.CharFilter(field_name='name', lookup_expr='endswith')
    # Фільтрує піци, назва яких містить зазначений текст
    name = filters.CharFilter(field_name='name', lookup_expr='contains')