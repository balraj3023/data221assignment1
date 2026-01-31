def timeConversion(seconds):
# validation for the seconds value
    if not isinstance(seconds, int) or seconds < 0 or seconds >= 86400:
        return "Invalid input"
# defining hours and minutes using seconds
    hours_24 = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60
# defining AM and PM
    if hours_24 == 0:
        hours = 12
        period = "AM"
    elif hours_24 < 12:
        hours = hours_24
        period = "AM"
    elif hours_24 == 12:
        hours = 12
        period = "PM"
    else:
        hours = hours_24 - 12
        period = "PM"
# ensuring the code returns in the correct order
    return f"{hours} {minutes} {secs} {period}"

print(timeConversion(67))