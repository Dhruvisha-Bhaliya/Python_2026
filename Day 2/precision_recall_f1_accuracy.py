# -*- coding: utf-8 -*-
"""
Created on Wed Nov 18 21:50:42 2026

@author: DELL
"""

# Precision : Out of all the positive predictions,how many were actually positive?

# Recall : Out of all actual positive cases, how many did the model correctly identify?

# F1 Score : combines Precision and Recall into one score

from sklearn.metrics import (
 accuracy_score,
 precision_score,
 recall_score,
 f1_score
 )

actual = [1,0,1,0,1]

predicted = [1,0,0,1,1]

print("Accuracy:", accuracy_score(actual, predicted))

print("Precision:", precision_score(actual, predicted))

print("Recall:", recall_score(actual, predicted))

print("F1 Score:", f1_score(actual, predicted))


"""
Metric	            Meaning

Accuracy	        Overall correct predictions
Confusion Matrix	Shows correct and incorrect predictions
Precision	        Correct positive predictions out of all predicted positives
Recall	            Correct positive predictions out of all actual positives
F1 Score	        Balance between precision and recall

"""