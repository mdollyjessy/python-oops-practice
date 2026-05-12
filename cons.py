class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
    
    def car_details(self):
        print(f"\nBrand: {self.brand}\n Model: {self.model}\n Year: {self.year}")
    
c1 = Car('Suzuki', 'Maruti 800', 1980)
c2 = Car('TATA', 'Range Rover', 2024)
c1.car_details()
c2.car_details()