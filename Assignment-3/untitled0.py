# -*- coding: utf-8 -*-
"""
Created on Sun Dec  6 00:31:00 2026

@author: DELL
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error,r2_score

df = pd.DataFrame({
    "Hours":[1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Score": [35, 40, 50, 55, 60, 65, 72, 78, 85, 90]
})

X = df[["Hours"]]
y = df["Score"]

X_train,X_test,y_train,y_test = train_test_split(X,test_size=0.2,random_state=42)

model = LinearRegression()
model.fit(X_train,y_train)
y_pred = model.predict(X_test)

print("Intercept: ",model.intercept_)
print("Slope: ",model.coef_[0])
print("R2:",r2_score(y_test,y_pred))
print("RMSE: ",np.sqrt(mean_squared_error(y_test, y_pred)))

plt.scatter(X, y, color="blue",label="Actual")
plt.plt(X,model.predict(X),color="red",label="Regression line")
plt.xlabel("Hour Studied")
plt.ylabel("Score")
plt.legend()
plt.show()

print("Predicted score for 7.5 hours:", model.predict(pd.DataFrame({"Hours": [7.5]}))[0])