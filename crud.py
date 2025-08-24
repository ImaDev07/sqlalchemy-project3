from models import User, Subscription, UserSubscription
from database import session
from datetime import timedelta

# Цены
def format_price(price):
    price_int = round(price)
    return f'{price_int} руб.'

#Добавление пользователей
def add_user(name):
    user = User(name=name)
    session.add(user)
    session.commit()
    print(f'Добавлен пользователь: {name}')

# Добавление подписки
def add_subscription(name, price):
    subscription = Subscription(name=name, price=price)
    session.add(subscription)
    session.commit()
    print(f'Добавлена подписка: {name}, цена: {format_price(price)}')

# Проверка подписки
def subscribe_user(user_id, subscription_id, start_date, duration_days=30):
    end_date = start_date + timedelta(days=duration_days)
    sub = UserSubscription(
        user_id=user_id,
        subscription_id=subscription_id,
        start_date=start_date,
        end_date=end_date
    )
    session.add(sub)
    session.commit()
    print(f'Пользователь {user_id} подписан на {subscription_id} с {start_date} до {end_date}')

# Поиск подписки пользователя
def get_user_subscriptions(user_id):
    user = session.get(User, user_id)
    if not user:
        print('Пользователь не найден')
        return
    print(f'Подписки пользователя {user.name}:')
    for us in user.subscriptions:
        price = format_price(us.subscription.price)
        print(f'- {us.subscription.name} ({price}) с {us.start_date} до {us.end_date}')


# Отмена подписки для пользователя
def unsubscribe_user(user_id, subscription_id):
    sub = session.query(UserSubscription).filter_by(user_id=user_id, subscription_id=subscription_id).first()
    if sub:
        session.delete(sub)
        session.commit()
        print(f'Подписка {subscription_id} отменена для пользователя {user_id}')
    else:
        print('Подписка не найдена')

# Удаление пользователя
def delete_user(user_id):
    user = session.get(User, user_id)
    if user:
        session.delete(user)
        session.commit()
        print(f'Пользователь {user.name} удален')
    else:
        print('Пользователь не найден')


# Стоимость подписок пользователя
def get_total_subscription(user_id):
    user = session.get(User, user_id)
    if not user:
        print('Пользователь не найден')
        return 0
    total = sum(us.subscription.price for us in user.subscriptions)
    price = format_price(total)
    print(f'Общая стоимость подписок пользователя {user.name}: {price}')
    return total
