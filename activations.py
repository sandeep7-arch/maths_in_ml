import numpy as np


#yeah these are more than enough ig

# OUR backpropagation will use this loss fn as I am not a big ass programmer to make it more scalable 

def RELU(x):
    return np.maximum(0 , x) # vectorized operations btw

# used for backpropagation
def derivative_RELU(x):
    return np.where(
        x>0,
        1,
        0
    )


def sigmoid(x):
    return np.where(
        x >= 0,
        1/(1+np.exp(-x)),
        np.exp(x)/(1+np.exp(x))
) 


def derivative_sigmoid(x):
    return np.where(
        x >= 0 , 
        np.exp(-x)/((1+np.exp(-x))**2),
        np.exp(x)/((1+np.exp(x))**2)
    )
