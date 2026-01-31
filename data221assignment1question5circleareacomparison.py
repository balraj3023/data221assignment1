import math

def circleAreaCoverage(radiusOfCircle1, radiusOfCircle2):
# make sure the numbers must be integers and positive
    if not isinstance(radiusOfCircle1, int) or not isinstance(radiusOfCircle2, int):
        return "Invalid input: both radii must be integers."
    if radiusOfCircle1 <= 0 or radiusOfCircle2 <= 0:
        return "Invalid input: both radii must be positive."
# calculate the circles area
    circlearea1 = math.pi * (radiusOfCircle1 ** 2)
    circlearea2 = math.pi * (radiusOfCircle2 ** 2)
# seperating the smaller and larger areas
    smaller = min(circlearea1, circlearea2)
    larger = max(circlearea1, circlearea2)
# taking the percent difference
    return (smaller / larger) * 100

print(circleAreaCoverage(4, 2))