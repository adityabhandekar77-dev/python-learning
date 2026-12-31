from functools import wraps 

def require_positive(func):
    @wraps(func)
    def wrapper(*args, **kwargs):

        for value in args:
            if isinstance(value, (int, float)) and value <= 0:
                raise ValueError("All arguments must be positive")


        for value in kwargs.values():
            if isinstance(value, (int, float)) and value <= 0:
                raise ValueError("All arguments must be positive")


        return func(*args, **kwargs)

    return wrapper


@require_positive
def calculate_area(length, width):
    return length * width



print(calculate_area(10, 5))
print(calculate_area(10,-5))
print(calculate_area(length=10, width=5))
            