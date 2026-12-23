# -*- coding: utf-8 -*-
"""
Created on Tue Nov 24 22:40:58 2026

@author: DELL
"""

# Support Vector Machine : Supervised Machine Learning algorithm used for 
#                          classification and regression.


from sklearn.svm import SVC

X = [
     [1,2],
     [2,3],
     [3,3],
     [6,7],
     [7,8],
     [8,8]
    ]

y = [0,0,0,1,1,1]

model = SVC(kernel="linear")

model.fit(X,y)

prediction = model.predict([[2,0]])

print("Prediction:",prediction)