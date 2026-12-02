class Package_Destination:

    def __init__(self,
                package_id: int,
                destination_id: int,
                visit_order: int,
                aditional_cost: float,
                status:str,
                id=None):
        
        self.package_id = package_id
        self.destination_id = destination_id
        self.visit_order = visit_order
        self.aditional_cost = aditional_cost
        self.status = status
        self.id = id

    def show_info(self) -> str:
        return f" ID: {self.id}\n Nombre: {self.name}\n País: {self.country}\n Precio base: {self.base_price}\n Disponible: {self.state}"