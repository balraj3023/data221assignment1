threshold = 100
product = 1
currentNumber = 1
# condition for the product integer
while product <= threshold:
    currentNumber = currentNumber + 1
    product *= currentNumber
# outputs
print("Final product:",product)
print("Integer that exceeded the threshold:",currentNumber)
