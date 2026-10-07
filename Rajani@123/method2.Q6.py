# Q6. Design a class Vehicle that:
# •	Keeps a record of service charge rate common to all vehicles.
# •	Each vehicle has a model, kilometers_run, and service history.
# •	Has a function to calculate service charge based on km and rate.
# •	Provides a method to update the service rate for all vehicles.
# •	Provides a static tool to check if a vehicle model is eligible for service (not older than 15 years).
# Demonstrate:
# 1.	Creating vehicles with different km and models.
# 2.	Updating the service rate.
# 3.	Showing charges and eligibility checks.
class Vehicle:
    charge_rate=10.1
    def __init__(self,model,kilometers_run,service_history):
        self.model=model
        self.kilometers_run=kilometers_run
        self.service_history=service_history
    def check(self):
        service_charge=self.kilometers_run*Vehicle.charge_rate
        return service_charge
    @classmethod
    def update(cls,new_rate):
        cls.charge_rate=new_rate
        return new_rate
    @staticmethod
    def eligibility(year):
        if year>=15:
            return True
        else:
            return False
v1=Vehicle("tata",1200,["2024 service"])
v2=Vehicle("hero",1000,["2024","2025"])
print(v1.check())
Vehicle.update(20.1)
print(v1.check())
print(Vehicle.eligibility(2))