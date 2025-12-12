import time

def time_calculator(func):
    def wrapper():
        start = time.time()
        func()
        end = time.time()
        print("Time taken:", end - start)
    return wrapper

@time_calculator
def test():
    for i in range(1000000):
        pass

test()
