import time
from functools import wraps

def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)   
        end = time.perf_counter()
        print(f"[TIMER] {func.__name__} took {end - start:.4f}s")
        return result                    
    return wrapper

@timer
def train_dummy_model(epochs):
    total = 0
    for i in range(epochs):
        total += i
    return total

output = train_dummy_model(1_000_000)
print("Result:", output)