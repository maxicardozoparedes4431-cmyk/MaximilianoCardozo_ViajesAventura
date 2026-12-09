class User:
    MIN_USERNAME = 3
    MAX_USERNAME = 40
    MIN_PASSWORD = 6
    ROLES = ("admin", "client")
    
    def __init__(
        self,
        username,
        password_hash,
        role="client",
        id=None,
        client_id=None,
    ):
        if id is not None and (type(id) is not int or id <= 0):
            raise ValueError("El ID del cliente debe ser positivo.")
        if client_id is not None and (
            type(client_id) is not int or client_id <= 0
        ):
            raise ValueError("El ID del cliente debe ser positivo.")
        self.id = id
        self.client_id = client_id
        self.username = self.normalize_username(username)
        self.password_hash = password_hash
        self.role = self.validate_role(role)

    def __str__(self):
        return f"Usuario: {self.username}, ID: {self.id}, Rol: {self.role}"

    @classmethod
    def normalize_username(cls, username):
        if not isinstance(username, str):
            raise TypeError("El usuario debe ser texto.")
        username = username.strip().lower()
        if not cls.MIN_USERNAME <= len(username) <= cls.MAX_USERNAME:
            raise ValueError("Usuario fuera del largo permitido.")
        if not all(character.isascii() and (character.isalnum() or character == "_")
            for character in username):
                raise ValueError("Use letras ASCII, números o guion bajo.")
        return username

    @classmethod
    def validate_password(cls, password):
        if not isinstance(password, str):
            raise TypeError("La contraseña debe ser texto.")
        if len(password) < cls.MIN_PASSWORD:
            raise ValueError(
        f"Use al menos {cls.MIN_PASSWORD} caracteres."
        )
        return password

    @classmethod
    def validate_role(cls, role):
        if not isinstance(role, str) or role not in cls.ROLES:
            raise ValueError("Rol no permitido.")
        return role


    def show_profile(self) -> str:
        return f"Nombre: {self.username}\n ID: {self.id}"