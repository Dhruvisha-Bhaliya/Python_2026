# -*- coding: utf-8 -*-
"""
Created on Wed Nov 18 22:01:47 2026

@author: DELL
"""

# Decision Tree Algorithm : Supervised Machine Learning Algorithm that makes
#                           predictions by asking a sequence of questions.
 
"""
Term	      Simple meaning

Root Node	    Starting point of the tree
Decision Node	A question or condition
Branch	        Path based on the answer
Leaf Node	    Final prediction

"""

# Decision Trees are useful when we want a model to make decisions based on multiple conditions.

from sklearn.tree import DecisionTreeClassifier

X = [[1],[2],[3],[4],[5],[6]]

y = [0,0,0,1,1,1]

model = DecisionTreeClassifier(random_state=42)

model.fit(X,y)

result = model.predict([[5]])

print("Prediction: ",result)

from sklearn.tree import plot_tree
import matplotlib.pyplot as plt

plt.figure(figsize=(10,5))

plot_tree(
    model,
    feature_names=["Study Hours"],
    class_names=["fail","pass"],
    )

plt.show()

"""
Important Concept: Overfitting

Decision Trees can sometimes memorize training data instead of learning general patterns.

This is called Overfitting.

Example:

Suppose a model learns every student's marks and study hours perfectly, but gives poor predictions for new students.

To reduce overfitting, we can control tree depth.

"""
