import numpy as np 
import random
# Dot product (element wise multiplication)
arr1 = np.array([5,7,3,8])
arr2 = np.array([8,1,6,2])

dot = np.dot(arr1 , arr2 )
print(dot)

rand = np.random.randint(0 ,11 , size=(3,3))
rand2 = np.random.randint(0 ,11 , size=(3,3))
mul = np.array(rand * rand2)
print(mul)

# Matrix multiplication (using '@' operator)

A = np.array([[1, 2],
[3, 4]])

B = np.array([[5, 6],
[7, 8]])

po = A @ B
print(po)
# The inner dimensions must match.

# p = (2,3) @ (2,2)
# this will fail as 3 != 2

# Identity matrix
I = np.eye(3)
print(I)

#Inverse
In = np.linalg.inv 