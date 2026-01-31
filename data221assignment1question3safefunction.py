# defining x^y
def power(x, y):
    return x ** y

pairs = [[5, 2], [3, -1], [4, 3], [2, 0]]

results = []
# adding conditions so negative y value pairs will be skipped
for x, y in pairs:
    if y < 0:
        continue
    results.append(power(x, y))

print(results)
