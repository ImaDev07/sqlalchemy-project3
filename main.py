from crud import (
    add_user, add_subscription, subscribe_user,
    get_user_subscriptions, unsubscribe_user, delete_user, get_total_subscription
)
from datetime import date

# Добавление пользователей
add_user('Iman')
add_user('Aysha')
add_user('Maksalina')

# Добавление подписок с ценой
add_subscription('YouTube Premium', 999.0)
add_subscription('Telegram Premium', 299.99)
add_subscription('Yandex Plus', 399.0)


subscribe_user(1, 1, date(2025, 1, 1))
subscribe_user(1, 2, date(2025, 2, 1))
subscribe_user(2, 1, date(2025, 3, 1))
subscribe_user(3, 3, date(2025, 4, 1))

#Подписки пользователя
get_user_subscriptions(1)

# Общая стоимость подписок пользователя
get_total_subscription(1)

#Отменить подписку Telegram Premium для пользователя
unsubscribe_user(1, 2)

# Проверка подписок пользователя после отмены
get_user_subscriptions(1)

# Проверка общей стоимости после отмены
get_total_subscription(1)

# Удаление пользователя
delete_user(3)
