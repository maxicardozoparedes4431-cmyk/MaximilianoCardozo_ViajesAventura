class Reservation:

    def __init__(self,
                name: str,
                start_date: str,
                end_date: str,
                base_price: float,
                state:bool,
                max_capacity: int,
                id=None):
        
        self.name = name
        self.start_date = start_date
        self.end_date = end_date
        self.base_price = base_price
        self.state = state
        self.max_capacity = max_capacity
        self.id = id

    def show_info(self) -> str:
        return f" ID: {self.id}\n Fecha de Inicio: {self.start_date}\n Fecha de Término: {self.end_date}\n Precio base: {self.base_price}\n Disponible: {self.state}"