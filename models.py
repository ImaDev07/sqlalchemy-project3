from sqlalchemy import Column, Integer, String, Date, ForeignKey, Float
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    subscriptions = relationship('UserSubscription', back_populates='user', cascade="all, delete-orphan")

class Subscription(Base):
    __tablename__ = 'subscriptions'

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    price = Column(Float, nullable=False)  #добавление цены
    users = relationship('UserSubscription', back_populates='subscription', cascade="all, delete-orphan")

class UserSubscription(Base):
    __tablename__ = 'user_subscriptions'

    user_id = Column(Integer, ForeignKey('users.id'), primary_key=True)
    subscription_id = Column(Integer, ForeignKey('subscriptions.id'), primary_key=True)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)

    user = relationship('User', back_populates='subscriptions')
    subscription = relationship('Subscription', back_populates='users')
