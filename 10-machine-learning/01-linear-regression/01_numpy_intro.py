import numpy as np

study_hours = np.array( [1, 2 , 3 , 4, 5])
marks = np.array( [20, 30 , 40 , 50, 60])


print(study_hours)
print(marks)

print(type(study_hours))
print(type(marks))

print(study_hours.shape)
print(marks.shape)

print(study_hours.dtype)
print(marks.dtype)


w = 12
b = 10

predictions = study_hours * w + b


difference = marks - predictions

squared_error = np.square(difference)

print(difference)
print(squared_error)
print(predictions)

loss = np.mean(squared_error)
print(loss)

