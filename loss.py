import numpy as np 
# Y - predicted , y - actual
def MSE(Y , y):
    return np.mean((Y-y)**2)

def RMSE(Y , y):
    return np.sqrt(np.mean((Y-y)**2))

def derivative_MSE(Y , y):
    return 2*np.mean((Y-y))
