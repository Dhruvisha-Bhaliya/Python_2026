# -*- coding: utf-8 -*-
"""
Created on Wed Nov 18 21:47:57 2026

@author: DELL
"""

# Confusion Matrix : is a table that compares actual results with predicted results

from sklearn.metrics import confusion_matrix

actual = [1, 0, 1, 0, 1]
predicted = [1, 0, 0, 1, 1]

prediction = confusion_matrix(actual, predicted)

print("Prediction: ",prediction)