import pandas as pd
data = {
    "A": [1, 2, 2, 1],
    "B": [3.1, 4.2, 1.5, 6.3],
    "C": [800, 150, 400, 210]
}
# create DataFrame
data_frame = pd.DataFrame(data)
# add computed column
data_frame["D"] = data_frame["A"] * data_frame["B"]
# print final DataFrame
print(data_frame)
