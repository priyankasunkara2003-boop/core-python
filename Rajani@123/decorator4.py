#4) Admin Access Check
user_role = "student"
def admin_only(func):
    def wrapper():
        if user_role != "admin":

            print("Access Denied")
        else:
            func()
    return wrapper
@admin_only
def dashboard():
    print("Welcome Admin")
dashboard()
