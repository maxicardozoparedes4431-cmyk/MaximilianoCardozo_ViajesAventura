class Client:

    def __init__(self, full_name:str, email:str, phone:str, id=None):
        self.full_name = full_name
        self.email = email
        self.phone = phone
        self.id = id

    def show_info(self) -> str:
        return f" ID: {self.id}\n Nombre: {self.full_name}\n Correo: {self.email}\n Teléfono: {self.phone}"