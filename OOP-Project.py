print("LUXURY RENTAL""\n")

class Customer:
    def __init__(self,name,phone_number):
        self.name=name
        self.phone=phone_number

class Car:
    def __init__(self,brand,model,daily_price):
        self.brand = brand
        self.model = model
        self.daily_price = daily_price
        self.availability = True
        self.customer=None

    def rent(self,customer):
        self.availability = False
        self.customer = customer

    def calculate_price(self,days):
        return self.daily_price*days

    def return_car(self):
        self.availability = True
        self.customer = None

class CarRentalSystem:
    def __init__(self):
        self.cars = []

    def add_car(self,car):
        self.cars.append(car)

    def show_cars(self):
        for i , car in enumerate(self.cars,start=1):
            print(i,"\n""Brand:",car.brand,"\n""Model:",car.model,"\n""Daily Price:",car.daily_price,"TL")

            if not car.availability:
                print("Rented by:",car.customer.name)
            else:
                print("Car is available!","\n")

    def select_car(self):
        self.show_cars()
        while True:
            try:
                car_number=int(input("Enter car number:"))
            except ValueError:
                print("Invalid car number!""\n")
                continue
            if car_number < 1 or car_number > len(self.cars):
                print("Invalid car number!""\n")
                continue
            return self.cars[car_number-1]

    def rent_car(self):
        car =self.select_car()

        if not car.availability:
            print("Car is not available!")
            return
        while True:

            try:
                days=int(input("Enter days:"))
            except ValueError:
                print("Invalid days!\n")
                continue
            if days < 1:
                print("Invalid days!\n")
                continue
            break
        total_price=car.calculate_price(days)
        print("Total Price:",total_price)
        while True:
            answer=input("Do you want to rent car?(Y/N):").lower()
            if answer=="y" or answer=="n":
                break
            print("Please enter YES(Y/y) or NO(N/n)!""\n")
        if answer=="n":
            print("Thank you for your time!""\n")
            return
        elif answer=="y":
            name=input("Enter your name:").strip()
            while name=="":
                print("Name cannot be empty!\n")
                name=input("Enter your name:").strip()
            phone_number=input("Enter your phone number:").strip()
            while phone_number=="":
                print("Phone number cannot be empty!\n")
                phone_number=input("Enter your phone number:").strip()
            customer=Customer(name,phone_number)
            car.rent(customer)
            print(name,"rented",car.brand,car.model,"for",days,"days.""\n""Total Price:",total_price,"TL""\n")

    def return_car_to_shop(self):
        car = self.select_car()
        if car.availability==True:
            print("Car is available!")
            return
        else:
            car.return_car()
            print("Car is returned!")

    def run(self):
        while True:
            print("1) Rent a car")
            print("2) Return a car")
            print("3) Exit")
            choice=input("Enter your choice:")
            if choice=="1":
                self.rent_car()
            elif choice=="2":
                self.return_car_to_shop()
            elif choice=="3":
                print("Thank you for your time!")
                break
            else:
                print("Invalid choice!")



system=CarRentalSystem()
system.add_car(Car("Audi","A8",5000))
system.add_car(Car("Porsche","Taycan",10000))
system.add_car(Car("Ford","Mustang",7500))
system.add_car(Car("BMW","520i",3450))
system.add_car(Car("Suzuki","Swift",2000))
system.run()