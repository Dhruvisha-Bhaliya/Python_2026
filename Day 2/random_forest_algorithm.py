# -*- coding: utf-8 -*-
"""
Created on Wed Nov 18 22:27:50 2026

@author: DELL
"""

# Random Forest Alogrithm :Random Forest is a Supervised Machine Learning algorithm
#                        that combines multiple Decision Trees to make a prediction.
 
from sklearn.ensemble import RandomForestClassifier

X  = [[1],[2],[3],[4],[5],[6],[7],[8]]

y = [0,0,0,0,1,1,1,1]

model = RandomForestClassifier(
    n_estimators=5, # This means the Random Forest will use 5 decision trees.
    random_state=42 # Controls random choices so the model can produce reproducible results.
    )

model.fit(X,y)

result = model.predict([[6]])

print("Prediction: ",result)


"""
Random Forest vs Decision Tree

Decision Tree	             Random Forest
Uses one tree	                 Uses multiple trees
Simple structure	             Combination of trees
Can overfit easily	             Often reduces overfitting
Usually faster to train	         Can take more time
Easy to visualize	             Harder to visualize as a whole

"""