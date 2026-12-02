class Destination:

    def __init__(self,
                name: str,
                country: str,
                description: str,
                base_price: float,
                state:bool,
                id=None):
        
        self.name = name
        self.country = country
        self.description = description
        self.base_price = base_price
        self.state = state
        self.id = id

    def show_info(self) -> str:
        return f" ID: {self.id}\n Nombre: {self.name}\n País: {self.country}\n Precio base: {self.base_price}\n Disponible: {self.state}"