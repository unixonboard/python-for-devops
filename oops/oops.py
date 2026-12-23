class Car:

    total_car = 0

    def __init__(self,brand,model):
        self.__brand = brand
        self.model = model
        Car.total_car += 1

    def full_name(self):
        return f"{self.__brand} {self.model}"

    def get_brand(self):
         return self.__brand + "!"

    def fuel_type(self):
             return " Petrol or Diesel"
    @staticmethod
    def general_description():
         return " Cars are means for transportation"

class ElectricCar(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand,model)
        self.battery_size = battery_size

    def full_name(self):
            return f"{super().full_name()} {self.battery_size}"
    
    def fuel_type(self):
         return " Electric Charge"


# my_tesla = ElectricCar("Tesla", "Model S", "85kWh")
# print(my_tesla.get_brand())
# print(my_tesla.model)
# print(my_tesla.battery_size)
# print(my_tesla.full_name())
# print(my_tesla.fuel_type()) 

# my_car = Car("Toyota", "Corolla")
# print(my_car.get_brand())
# print(my_car.model)
# print(my_car.full_name())

my_new_car = Car("Tata", "Safari")
print(my_new_car.get_brand())
print(my_new_car.model)
print(my_new_car.fuel_type())

# print(Car.total_car)
# print(my_car.general_description())
# print(Car.general_description())

my_new_car.get_brand = "Tesla"
my_new_car.model = "city"