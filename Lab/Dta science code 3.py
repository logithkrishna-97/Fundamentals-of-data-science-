
import numpy as np


house_data = np.array([
    [3, 1200, 200000],
    [5, 1800, 350000],
    [4, 1500, 280000],
    [6, 2200, 450000],
    [5, 2000, 400000],
    [3, 1300, 220000]
])

selected_houses = house_data[house_data[:, 0] > 4]

average_price = np.mean(selected_houses[:, 2])

print("Houses with more than 4 bedrooms:")
print(selected_houses)

print("Average sale price:", average_price)
