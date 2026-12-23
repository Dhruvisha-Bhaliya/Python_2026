# -*- coding: utf-8 -*-
"""
Created on Wed Nov 18 22:35:34 2026

@author: DELL
"""

# KNN = K-Nearest Neighbors : checks the nearest existing data points and uses 
#                             them to predict the result of new data.

"""
It is a Supervised Machine Learning algorithm used for:
    
- Classification
- Regression

"""

from sklearn.neighbors import KNeighborsClassifier

X = [[1],[2],[3],[4],[5],[6],[7],[8]]

y = [0,0,0,0,1,1,1,1]

model = KNeighborsClassifier(n_neighbors=5) # checks 5 nearest neighbors

model.fit(X,y)

result = model.predict([[5.5]])

print("Prediction: ",result)


"""
Important Concept: Feature Scaling

Suppose our dataset has two features:
    
- Age: 18 to 60
- Salary: 10,000 to 1,00,000

Salary numbers are much larger than age numbers. Since KNN uses distance, salary could dominate the distance calculation.

To solve this, we use Feature Scaling.

"""

from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)
