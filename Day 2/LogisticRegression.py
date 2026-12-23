# -*- coding: utf-8 -*-
"""
Created on Wed Nov 18 21:39:50 2026

@author: DELL
"""

from sklearn.linear_model import LogisticRegression

X = [[1],[2],[3],[4],[5],[6]]

y = [0,0,0,1,1,1]

model = LogisticRegression();

model.fit(X,y)

prediction = model.predict([[3]])
probability = model.predict_proba([[4.5]])

print("Prediction: ",prediction)

print("Probability: ",probability)