# 5. Movie Ticket Booking System Using Multilevel Inheritance
# Class 1: Movie
# • Create a method ticket(movie) that returns the ticket price.
# Class 2:

# Create the following methods:
# • movies() – Display the available movies.
# • selection() – Allow the user to book multiple tickets.
# • billing() – Display the total amount and add a booking charge of ₹30.
# Class 3: Customer (inherits Booking)
# • Create an object and call the selection() method.
class Movie:
    def __init__(self):
        self.movie_list={"bahubali":400,
                    "og":250,
                    "pushpa":250,
                    "committe kurollu":150
        }
    def ticket(self,movie):
        return self.movie_list.get(movie, "Item not available")

class Booking (Movie):
    def  movies(self):
        print("MOVIES LIST")
        print("bahubali:400")
        print("og:250")
        print("pushpa:250")
        print("committe kurollu:150")
    def selection(self):
        self.total=0
        while True:
            self.book=input("Enter movie name or if done click done:")
            if self.book.lower()== "done":
                break
            cost=self.ticket(self.book)
            if cost!= "Item not available":
                self.total+= cost
                print(f"{self.book} is added price is {cost}")
            else:
                print("Item not available")
        self.billing()
    def billing(self):
        booking_charge=30
        grand_total=self.total+booking_charge
        print("\nTOTAL BILL")
        print(f"Ticket total      : ₹{self.total}")
        print(f"Booking charge  : ₹{booking_charge}")
        print(f"Total bill      : ₹{grand_total}")
class Customer (Booking):
    pass
c=Customer()
c.movies()
c.selection()


