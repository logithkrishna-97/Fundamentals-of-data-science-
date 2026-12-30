
import numpy as np

fuel_efficiency = np.array([25, 30, 35, 40, 45])

average = np.mean(fuel_efficiency)

car1 = fuel_efficiency[0]
car2 = fuel_efficiency[4]

improvement = ((car2 - car1) / car1) * 100

print("Fuel Efficiency:", fuel_efficiency)
print("Average Fuel Efficiency:", average, "MPG")
print("Percentage Improvement:", improvement, "%")
