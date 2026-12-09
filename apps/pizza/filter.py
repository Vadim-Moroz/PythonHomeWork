from django_filters import rest_framework as filters




class PizzaFilter(filters.FilterSet):
    lt = filters.NumberFilter(field_name='price', lookup_expr='lt')
    gt = filters.NumberFilter(field_name='price', lookup_expr='gt')
    eq = filters.NumberFilter(field_name='price', lookup_expr='eq')
    order=filters.OrderingFilter(
        fields={
            'id',
            'name',
            'price',
            'size',
            'created_at',
            'updated_at',
        }
    )
    name_start = filters.CharFilter(field_name='name', lookup_expr='startswith')
    name_end = filters.CharFilter(field_name='name', lookup_expr='endswith')
    name = filters.CharFilter(field_name='name', lookup_expr='contains')