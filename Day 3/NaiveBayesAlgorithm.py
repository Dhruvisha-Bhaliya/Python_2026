# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

# Naive Bayes is a Supervised Machine Learning algorithm that uses 
# probability to predict a class.

from sklearn.naive_bayes import MultinomialNB

# Each row contains counts for:
# [the word "win", the word "meeting"]
X = [
     [3,0],  # email with "win" 3 times, "meeting" 0 times
     [2,0],
     [0,3],  # email with "win" 0 times, "meeting" 3 times
     [0,2]
    ]

# 1 = Spam, 0 = Not Spam
y = [1,1,0,0]

# Create the model
model = MultinomialNB()

# Train the model
model.fit(X,y)

# Predict for an email with "win" twice
# and "meeting" zero times
prediction = model.predict([[2,0]])

print(prediction)
