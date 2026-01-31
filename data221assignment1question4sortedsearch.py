from random import random

random_values = [random() for i in range(20)]
x = random()

#sort the list
random_values.sort()

# find indices where value >= x
indices = []

for i, value in enumerate(random_values):
    if value >= x:
        indices.append(i)

# print the required output
print("Sorted list:", random_values)
print("x:", x)


if indices:
    print("First matching index:", indices[0])
else:
    print("No values greater than or equal to x")
