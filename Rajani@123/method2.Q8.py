#Q8. Create a HotelRoom class that:
#Keeps a base price per night (shared).
#•Each room has room_number, nights_booked, and guest_name.
#•Has a method to calculate total bill.
#•Allows updating the base price across all rooms.
#•Provides a static utility to check if a number of nights is valid (e.g., positive integer only).
#Demonstrate:
#1.Creating rooms and bookings.
#2.Changing base price.
#3.Checking bill updates and validation.

class HotelRoom:
    base_price = 1000

    def __init__(self, room_number, nights_booked, guest_name):
        self.room_number = room_number
        self.nights_booked = nights_booked
        self.guest_name = guest_name

    def bill(self):
        total_bill = self.nights_booked * HotelRoom.base_price
        return total_bill

    @classmethod
    def update(cls, new_price):
        cls.base_price = new_price

    @staticmethod
    def valid(nights):
        if nights > 0:
            return True
        else:
            return False


r1 = HotelRoom(101, 3, "Sweety")
r2 = HotelRoom(102, 5, "Rahul")

print("Bill of Room 1:", r1.bill())
print("Bill of Room 2:", r2.bill())

HotelRoom.update(1500)

print("\nAfter Updating Base Price")
print("Bill of Room 1:", r1.bill())
print("Bill of Room 2:", r2.bill())

print("\nValidation")
print(HotelRoom.valid(3))
print(HotelRoom.valid(-2))