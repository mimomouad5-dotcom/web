import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Generate data using NumPy
np.random.seed(42)

data = {
    "Student": ["Ali", "Sara", "Ahmed", "Lina", "Omar"],
    "Math": np.random.randint(10, 20, 5),
    "Physics": np.random.randint(10, 20, 5),
    "Computer": np.random.randint(10, 20, 5)
}

# 2. Create DataFrame using pandas
df = pd.DataFrame(data)

# 3. Calculate average
df["Average"] = df[["Math", "Physics", "Computer"]].mean(axis=1)

print("Students Data:")
print(df)

# 4. Plot using Matplotlib
plt.figure(figsize=(8, 5))
plt.bar(df["Student"], df["Average"])
plt.title("Students Average Grades")
plt.xlabel("Students")
plt.ylabel("Average")
plt.show()

# 5. Plot using Seaborn
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="Student", y="Average")
plt.title("Average Grades using Seaborn")
plt.show()