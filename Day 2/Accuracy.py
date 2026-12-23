# -*- coding: utf-8 -*-
"""
Created on Wed Nov 18 21:45:08 2026

@author: DELL
"""

# Accuracy : tells how many predictions are correct out of all predictions

from sklearn.metrics import accuracy_score

actual = [1,0,1,1,0]

predicted = [1,0,1,0,0]

accuracy = accuracy_score(actual, predicted)
print("Accuracy: ",accuracy)