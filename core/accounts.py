from django.contrib.auth import get_user_model
from django.db import IntegrityError, transaction


def username_exists(username):
    User = get_user_model()
    return User.objects.filter(username__iexact=username).exists()


def email_exists(email):
    User = get_user_model()
    return User.objects.filter(email__iexact=email).exists()


def create_account(username, email, raw_password):
    User = get_user_model()
    with transaction.atomic():
        if username_exists(username):
            raise ValueError('Цей логін уже використовується.')
        if email_exists(email):
            raise ValueError('Ця email-адреса вже зареєстрована.')
        try:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=raw_password,
            )
        except IntegrityError as error:
            raise ValueError('Цей логін уже використовується.') from error

    return {'username': user.username, 'email': user.email}


def authenticate_account(username, raw_password):
    User = get_user_model()
    account = User.objects.filter(username__iexact=username, is_active=True).first()
    if not account or not account.check_password(raw_password):
        return None
    return {'username': account.username, 'email': account.email}


def account_for_username(username):
    User = get_user_model()
    account = User.objects.filter(username__iexact=username, is_active=True).first()
    if not account:
        return None
    return {'username': account.username, 'email': account.email}
