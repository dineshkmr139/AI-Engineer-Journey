import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

# Historical synthetic ticket data
X = np.array([[1], [2], [3], [4], [5]])

# Resolution time in hours
y = np.array([2, 4, 6, 8, 10])

#create model
model = LinearRegression()
model.fit(X,y)
pred = model.predict([[6]])
print(pred)