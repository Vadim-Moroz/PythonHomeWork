from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response

# Розбиває дані на сторінки
class PagePagination(PageNumberPagination):
    # Кількість об'єктів на одній сторінці за замовчуванням
    page_size = 3
    # Обмежує максимальну кількість об'єктів на сторінці
    max_page_size = 10
    # Можливість задавати розмір сторінки
    page_size_query_param = 'size'
    # Задає формат виводу відповіді
    def get_paginated_response(self, data):
        return Response({
            # Кількість об'єктів
            'total_items': self.page.paginator.count,
            # Кількість сторінок
            'total_pages': self.page.paginator.num_pages,
            # Вказує чи є попередня сторінка, якщо так то 'True' якщо ні то 'False'
            'prev':bool(self.get_previous_link()),
            # Вказує чи є наступна сторінка якщо так то 'True' якщо ні то 'False'
            'next':bool(self.get_next_link()),
            # Відображає серіалізовані дані сторінки
            'data':data,
        })