# Глобальні налаштування Django REST Framework
REST_FRAMEWORK = {
    # Визначає формати відповідей API (стандартні для DRF)
    'DEFAULT_RENDERER_CLASSES': [
        # Перетворює дані відповіді на JSON
        'rest_framework.renderers.JSONRenderer',
        # Дозволяє відображати API у браузері у вигляді HTML
        'rest_framework.renderers.BrowsableAPIRenderer',
    ],
}
