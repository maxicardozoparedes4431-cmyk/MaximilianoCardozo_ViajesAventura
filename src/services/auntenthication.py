import bcrypt

from dominio.user import User
from persistence.user_dao import UserDAO

MAX_BYTES_BCRYPT = 72

def create_hash(password):
    password = User.validate_password(password)
    password_bytes = password.encode("utf-8")
    if len(password_bytes) > MAX_BYTES_BCRYPT:
        raise ValueError("Máximo 72 bytes UTF-8 para bcrypt.")
    return bcrypt.hashpw(
    password_bytes, bcrypt.gensalt()
    ).decode("utf-8")

def register_user(client_id, username, password, role):
    username = User.normalize_username(username)
    if UserDAO.find_by_username(username) is not None:
        raise ValueError("No se pudo crear esa cuenta.")
    stored_hash = create_hash(password)
    user = User(username, stored_hash, client_id, role)
    return UserDAO.register_user(user)

def authenticate(username, password):
    username = User.normalize_username(username)
    if not isinstance(password, str):
        return None
    password_bytes = password.encode("utf-8")
    if not 0 < len(password_bytes) <= MAX_BYTES_BCRYPT:
        return None
    account = UserDAO.find_by_username(username)
    if account is None:
        print(f"No se encontró la cuenta para el usuario: {username}")
        return None
    try:
        password_valid = bcrypt.checkpw(
            password_bytes, account.password_hash.encode("utf-8")
        )
    except ValueError:
        return None

    if not password_valid:
        return None
    return User(
        id=account.id,
        client_id=account.client_id,
        username=account.username,
        password_hash=account.password_hash,
        role=account.role
    )