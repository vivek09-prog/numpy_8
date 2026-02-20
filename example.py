import numpy as np

x = np.array([[1,2],[3,4],[5,6]])
y = np.array([0.5, 1])


y_pred = x @ y
print(y_pred)