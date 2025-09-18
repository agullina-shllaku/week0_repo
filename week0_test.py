import numpy as np

import matplotlib.pyplot as plt

heart_rates = np.array([72, 75, 78, 80, 76, 74, 73, 77, 79, 81])

mean_hr = np.mean(heart_rates)
std_hr = np.std(heart_rates)

print(f"Mean heart rate: {mean_hr:.2f} bpm")
print(f"Standard deviation: {std_hr:.2f} bpm")

plt.plot(heart_rates, marker='o')
plt.title('Heart Rates of Subjects')
plt.xlabel('Subject')
plt.ylabel('Heart Rate (bpm)')
plt.grid(True)
plt.show()