def batch_generator(data, batch_size):
    if batch_size <= 0:
        raise ValueError("Batch size must be greater than zero")


    for i in range(0, len(data), batch_size):
        yield data[i:i + batch_size]



numbers = [1, 2 ,3 ,4 ,5 ,6 ,7, 8, 9 , 10]

for batch in batch_generator(numbers, 3):
    print(batch)