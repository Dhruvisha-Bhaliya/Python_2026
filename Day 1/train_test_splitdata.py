# -*- coding: utf-8 -*-
"""
Created on Sat Nov 14 12:27:24 2026

@author: DELL
"""

# STEP 1: Import libraries
import pandas as pd

# Import Linear Regression algorithm
from sklearn.linear_model import LinearRegression

# Import function to divide data into training and testing
from sklearn.model_selection import train_test_split

# Import MAE to measure prediction errors
from sklearn.metrics import mean_absolute_error


# STEP 2: Create dataset

data = {
        "Study_Hours":[1,2,3,4,5,6,7,8,9,10],
        "Marks":[20,30,40,50,60,70,80,90,95,100]
        }

df = pd.DataFrame(data)

print("Complete Dataset:")
print(df)


# STEP 3: Separate input and output

# X = Input feature (study hours)
X = df[["Study_Hours"]]

# y = Target (marks)
y = df["Marks"]


# STEP 4: Divide the dataset

X_train,X_test,y_train,y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# Display how many records are in each part

print("\nTraining records:", len(X_train))
print("Testing records:", len(X_test))


# STEP 5: Create the model

model = LinearRegression()


# STEP 6: Train the model using ONLY training data

model.fit(X_train,y_train)

print("\nModel training completed!")

# STEP 7: Predict marks using testing input

predictions = model.predict(X_test)


# STEP 8: Compare actual and predicted marks

results = pd.DataFrame({
    "Study_Hours":X_test["Study_Hours"].values,
    "Actual_Marks":y_test.values,
    "Predicted_Marks":predictions
})

print(results)


# STEP 9: Calculate model error

mae = mean_absolute_error(y_test, predictions)
print(mae)

