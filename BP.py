import numpy as np
from loss.py import derivative_MSE
from activations.py import derivative_RELU 

epsilon = 1e-8 # some small number to avoid division by zero

# some complex back propagation thats it
def adam_optimizer(Layer , lr , beta_1 , beta_2 , expected , actual , t):
    m = beta_1*Layer.m_prevW + (1-beta_1)*Layer.dw
    v = beta_2*Layer.v_prevW + (1-beta_2)*(Layer.dw**2)
    m_h = m/(1-beta_1**(t+1))
    v_h = v/(1-beta_2**(t+1))

    Layer.weights -= lr*m_h/(np.sqrt(v_h)+epsilon)
    Layer.m_prevW = m
    Layer.v_prevW = v

    m_b = beta_1*(Layer.m_prevB)+ (1-beta_1)*Layer.db
    v_b = beta_2*(Layer.v_prevB)+ (1-beta_2)*(Layer.db**2)

    mb_h = m_b/(1-beta_1**(t+1))
    vb_h = v_b/(1-beta_2**(t+1))

    Layer.bias -= lr*mb_h/(np.sqrt(vb_h)+epsilon)
    Layer.m_prevB = m_b
    Layer.v_prevB = v_b

    
#NAIVE BACK PROPAGATION 
def back_propagation(Layer , z , expected , actual , alpha : float): # alpha is the LR
    #does vector calculaitions btw so no need to worry about loops but I do wanna try that also
    delta = derivative_MSE(expected , actual)*derivative_RELU(z)
    Layer.dw = delta@z.T
    Layer.db = np.sum(delta , axis=1 , keepdims = True)

    Layer.weights -= alpha*Layer.dw
    Layer.bias -= alpha*Layer.db

    

    

    


