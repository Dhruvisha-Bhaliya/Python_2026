# -*- coding: utf-8 -*-
"""
Created on Sun Oct 18 18:14:18 2026

@author: DELL
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error,r2_score

df = pd.read_csv("Student_Performance[1].csv")
print("Shape:",df.shape)
print(df.head(),"\n")
print("Missing values:\n",df.isnull().sum(),"\n")
print(df.describe(),"\n")


# 2. Select features and target -----------------------------------------
X = df[["Hours Studied", "Previous Scores"]]
y = df["Performance Index"]
 
print("Correlation with Performance Index:")
print(df[["Hours Studied", "Previous Scores", "Performance Index"]].corr()["Performance Index"], "\n")
 
# 3. Train / test split (80/20) -----------------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
 
# 4. Train model ---------------------------------------------------------
model = LinearRegression()
model.fit(X_train, y_train)
 
print("Intercept:", round(model.intercept_, 4))
for name, coef in zip(X.columns, model.coef_):
    print(f"Coefficient of {name}: {coef:.4f}")
 
# 5. Evaluate ------------------------------------------------------------
y_pred = model.predict(X_test)
mae  = mean_absolute_error(y_test, y_pred)
mse  = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2   = r2_score(y_test, y_pred)
print(f"\nMAE : {mae:.4f}\nMSE : {mse:.4f}\nRMSE: {rmse:.4f}\nR2  : {r2:.4f}")
 
# 6. Visualise -----------------------------------------------------------
fig, axes = plt.subplots(1, 3, figsize=(17, 4.5))
 
axes[0].scatter(df["Hours Studied"], df["Performance Index"], alpha=0.2)
axes[0].set(title="Hours Studied vs Performance", xlabel="Hours Studied", ylabel="Performance Index")
 
axes[1].scatter(df["Previous Scores"], df["Performance Index"], alpha=0.2, color="green")
axes[1].set(title="Previous Scores vs Performance", xlabel="Previous Scores", ylabel="Performance Index")
 
axes[2].scatter(y_test, y_pred, alpha=0.3, color="orange")
axes[2].plot([y.min(), y.max()], [y.min(), y.max()], "r--")
axes[2].set(title="Actual vs Predicted", xlabel="Actual", ylabel="Predicted")
 
plt.tight_layout()
plt.savefig("student_performance_plots.png", dpi=120)
 
# 7. Predict for new students -------------------------------------------
new_students = pd.DataFrame({"Hours Studied": [2, 5, 8],
                             "Previous Scores": [50, 70, 90]})
new_students["Predicted Performance"] = model.predict(new_students[["Hours Studied", "Previous Scores"]]).round(2)
print("\nPredictions for new students:\n", new_students)

 