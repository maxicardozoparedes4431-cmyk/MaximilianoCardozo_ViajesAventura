class Reservation:

    def __init__(self, customer_id: int,
                package_id: int,
                reservation_date: str,
                people_count: int,
                total_cost: float, status:str, 
                id=None):
        
        self.customer_id = customer_id
        self.package_id = package_id
        self.reservation_date = reservation_date
        self.people_count = people_count
        self.total_cost = total_cost
        self.status = status
        self.id = id

    def show_info(self) -> str:
        return f" ID: {self.id}\n Fecha de reserva: {self.reservation_date}\n Costo total: {self.total_cost}\n Estado: {self.status}"