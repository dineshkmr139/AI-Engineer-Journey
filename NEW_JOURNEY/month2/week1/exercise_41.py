import pandas as pd
from sklearn.tree import DecisionTreeClassifier

X = [
    [2, 100],
    [15, 800],
    [5, 250],
    [20, 1200]
]

# Labels
y = ["Low", "High", "Low", "High"]

# create a model
model = DecisionTreeClassifier(random_state=42)

# train the model
model.fit(X,y)

#prediction
prediction = model.predict([[6,300]])
print(prediction[0])