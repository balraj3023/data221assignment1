def distributionAnalysis(numbers):
    result = {}
    list_length = len(numbers)
    # creating the percentage value for elements that are >=
    for key in sorted(set(numbers)):
        count = 0
        for value in numbers:
            if value <= key:
                count += 1
        result[key] = round((count / list_length) * 100, 2)

    return result

print(distributionAnalysis([4, 4, 3, 5, 6,]))