import numpy as np


class Linear:
    def __init__(self , input : int , output : int , dtype : float):
        self.prev_layer = np.zeros((input  , 1) , dtype = dtype)
        self.curr_layer = np.zeros((output , 1) , dtype = dtype)
        self.weights = np.zeros((output , input))
        self.bias = np.zeros((output , 1))

        
# class Layer:
#     def __init__(self , n : int , dtype:int):
#         self.layer = np.zeros(n , dtype = dtype)
    


# now this one has it's own forward function btwwwwwww
class forward:
    def output(x , layers):
        layers.curr_layer = layers.weights@x + net.bias

