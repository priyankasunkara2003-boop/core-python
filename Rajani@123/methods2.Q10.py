#Q9. Design a LibraryMember class that:
#Tracks total active members.
#Each member has a name and books_borrowed count.
#Has a function to borrow books, with borrowing limit common to all.
#Allows updating borrowing limit globally.
#Has a static function to check if book title is valid (non-empty string, reasonable length).
#Demonstrate:
#1.Borrowing books for multiple users.
#2.Changing borrowing limits.
#3.Validating book titles before borrowing.

#Q10. Create a class Member that:
#Has a shared BMI limit for “fit” status.
#Each member stores name, height, weight.
#Has a method to calculate BMI and check fit status.
#Provides a function to update BMI limit for all members.
#Offers a tool to check if height and weight entered are valid numbers.
#Demonstrate:
#1.Creating multiple members.
#2.Updating BMI standard.
#3.Displaying fit status and input validity.


class LibraryMember:
    total_members = 0
    borrow_limit = 3

    def __init__(self, name):
        self.name = name
        self.books_borrowed = 0
        LibraryMember.total_members += 1

    def borrow_book(self, title):
        if LibraryMember.valid(title):
            if self.books_borrowed < LibraryMember.borrow_limit:
                self.books_borrowed += 1
                print(self.name, "borrowed", title)
            else:
                print("Borrow limit reached")
        else:
            print("Invalid book title")

    @classmethod
    def update(cls, new_limit):
        cls.borrow_limit = new_limit

    @staticmethod
    def valid(title):
        if title != "" and len(title) <= 30:
            return True
        else:
            return False


m1 = LibraryMember("Sweety")
m2 = LibraryMember("Rahul")

m1.borrow_book("Python")
m1.borrow_book("AI Basics")
m2.borrow_book("Data Science")

print("Books Borrowed by Sweety:", m1.books_borrowed)
print("Books Borrowed by Rahul:", m2.books_borrowed)

print("Total Members:", LibraryMember.total_members)

LibraryMember.update(5)

print("New Borrow Limit:", LibraryMember.borrow_limit)

m1.borrow_book("Machine Learning")

print(LibraryMember.valid("Python"))
print(LibraryMember.valid(""))