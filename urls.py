BASE_URL = 'https://stellarburgers.education-services.ru'

# API endpoints
REGISTER_USER = f'{BASE_URL}/api/auth/register'
USER_AUTH = f'{BASE_URL}/api/auth/user'
LOGIN_USER = f'{BASE_URL}/login'

# Страницы
USER_PROFILE = f'{BASE_URL}/account/profile'
FORGOT_PASSWORD = f'{BASE_URL}/forgot-password'
RESTORE_PASSWORD = f'{BASE_URL}/reset-password'
ORDER_HISTORY = f'{BASE_URL}/account/order-history'
ORDER_LIST = f'{BASE_URL}/feed'