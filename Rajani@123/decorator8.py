#8) Double Message Wrapper
def messages(func):
    def wrapper():
        print("Initializing...")
        func()
        print("Cleanup Complete")
    return wrapper
@messages
def task():
    print("Function Logic Runs")
task()


