# -*- coding: utf-8 -*-
"""
Created on Wed Nov 18 21:26:59 2026

@author: DELL
"""

# MAE = Mean Absolute Error : Average absolute prediction error

from sklearn.metrics import mean_absolute_error

actual = [80,60,90,70]
predicted = [78,65,88,72]

mae = mean_absolute_error(actual, predicted)

print("MAE: ", mae)

# MSE = Mean Squared Error : Squares each error and calculate its average

# RMSE = Root Mean Squared Error : Square root of MSE

# R² Score = how well model explains the variation in the actual data

from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score

actual = [50,60,70,80]

predicted = [48,65,68,75]
# predicted = [50,60,70,80]

maee = mean_absolute_error(actual, predicted)
mse = mean_squared_error(actual, predicted)

rmse = mse ** 0.5

r2 = r2_score(actual,predicted)

print("MAE:", mae)
print("MSE:", mse)
print("RMSE:", rmse)
print("R2 Score:", r2)

"""
MAE = 3.5 → Average absolute prediction error is 3.5 marks.
MSE = 14.5 → Average squared error is 14.5.
RMSE = 3.81 → Typical error scale is around 3.81 marks.
R² = 0.884 → The model explains about 88.4% of the variation in these actual marks.
"""