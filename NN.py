import numpy as np


class Linear_NN:
    def __init__(self , input : int , output : int):
        self.weights = np.zeros((output , input))
        self.bias = np.zeros((n , 1))
        
class Layer:
    def __init__(self , n : int , dtype:int):
        self.layer = np.zeros(n , dtype = dtype)



