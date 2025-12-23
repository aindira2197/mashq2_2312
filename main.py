class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def calculate_pay(self):
        return self.salary

class Manager(Employee):
    def __init__(self, name, salary, bonus):
        # Ota klass xususiyatlarini yuklash
        super().__init__(name, salary)
        self.bonus = bonus

    # Metodni qayta talqin qilish (Polimorfizm)
    def calculate_pay(self):
        return self.salary + self.bonus

# Foydalanish:
emp1 = Employee("Ali", 3000)
mgr1 = Manager("Vali", 5000, 1500)

print(f"Xodim {emp1.name} maoshi: {emp1.calculate_pay()}$")
print(f"Menejer {mgr1.name} maoshi: {mgr1.calculate_pay()}$")
