# -*- coding: utf-8 -*-
"""
Created on Sat Nov 14 11:31:43 2026

@author: DELL
"""

# ============================================================
# PROJECT: STUDENT MARKS PREDICTION USING MACHINE LEARNING
# ALGORITHM: LINEAR REGRESSION
# ============================================================

# STEP 1: IMPORT REQUIRED LIBRARIES

# Pandas is used to create and manage data in table format.
import pandas as pd

# Matplotlib is used to create graphs and visualize data.
import matplotlib.pyplot as plt

# LinearRegression is the ML algorithm we will use.
from sklearn.linear_model import LinearRegression


# STEP 2: CREATE OUR DATASET

# We are creating sample data of students.
# Study_Hours = Number of hours a student studies.
# Marks = Marks obtained by that student.

data = {
        "Study_Hours" : [1,2,3,4,5,6],
        "Marks": [20,30,40,50,60,70]
        }

# Convert our dictionary into a Pandas DataFrame (table).
df = pd.DataFrame(data)

# Display the complete dataset.
print("STUDENT DATASET:")
print(df)


# STEP 3: SEPARATE INPUT (X) AND OUTPUT (y)

# X contains the input feature.
# We give study hours to the model.
X = df[["Study_Hours"]]

# y contains the target/output.
# We want the model to predict marks.
y = df["Marks"]


# STEP 4: CREATE THE MACHINE LEARNING MODEL

# We create a Linear Regression model.
# At this stage, the model has not learned from our data yet.
model = LinearRegression()


# STEP 5: TRAIN THE MODEL

# fit() trains the model using our input (X) and output (y).
# The model learns the relationship between study hours and marks.
model.fit(X,y)

print("\nMODEL TRAINING COMPLETED!")


# STEP 6: CHECK WHAT THE MODEL HAS LEARNED

# Linear Regression learns an equation:
# Marks = (Coefficient * Study Hours) + Intercept

# Coefficient tells us how much predicted marks change
# when study hours increase by one.
coefficient = model.coef_[0]

# Intercept is the predicted marks when study hours are zero.
intercept = model.intercept_

print("\nMODEL LEARNED:")
print("Coefficient:", coefficient)
print("Intercept:", intercept)


# STEP 7: MAKE A PREDICTION FOR A NEW STUDENT

# This is a new student who studies for 5 hours.
# We don't provide the actual marks.
# The model must predict the marks.
new_student = pd.DataFrame({
    "Study_Hours":[5]
   })

# predict() uses the trained model to predict marks.
prediction = model.predict(new_student)


print("\nNEW STUDENT PREDICTION:")
print("Study Hours:", 5)
print("Predicted Marks:", prediction[0])



# STEP 8: VISUALIZE OUR DATA AND MODEL

# Display the original student data as blue scatter points.
plt.scatter(
    X["Study_Hours"],
    y,
    label="Actual Student Data"
)

# Draw the regression line learned by our model.
plt.plot(
    X["Study_Hours"],
    model.predict(X),
    label="Predicted Regression line"
    )

# Add labels and a title to the graph.
plt.xlabel("Study_Hours")
plt.ylabel("Exam Marks")
plt.title("Student Marks Prediction using Linear Regression")

# Display the legend.
plt.legend()

# Display the graph.
plt.show()


# ============================================================
# PROJECT COMPLETED!
# ============================================================