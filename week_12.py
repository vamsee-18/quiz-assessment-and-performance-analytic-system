import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

scores = [50, 60, 70, 80, 90]

# NumPy
print("Average:", np.mean(scores))
print("Max:", np.max(scores))

# Pandas
df = pd.DataFrame({"Scores": scores})
print(df.describe())

# Matplotlib
plt.plot(scores)
plt.title("Score Trend")
plt.show()
