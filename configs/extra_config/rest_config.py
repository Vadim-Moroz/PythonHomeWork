
# Глобальні налаштування Django REST Framework
REST_FRAMEWORK = {
    # Визначає доступні формати відображення відповіді
    'DEFAULT_RENDERER_CLASSES': [
        # Забезпечує відображення даних у форматі JSON
        'rest_framework.renderers.JSONRenderer',
    ],
    # Підключає власний клас пагінації для всього проєкту
    'DEFAULT_PAGINATION_CLASS': 'apps.core.pagination.PagePagination',

    # Визначає механізми фільтрації записів
    'DEFAULT_FILTER_BACKENDS': (
        # Підключає DjangoFilterBackend, який забезпечує фільтрацію та сортування за параметрами URL
            'django_filters.rest_framework.DjangoFilterBackend',
        ),
}
