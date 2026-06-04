import numpy as np

''' Gradient Descent '''
# method used to minimize J(theta) by iteratively updating the values of theta
""" Formula 0j(new) := 0j(old) - Alpha x derivative of values of 0j"""

# For example:
# Our data is given
X = np.array([1,2,3])
Y = np.array([3,5,7])

# Let's compute Y = mx + b

# we will take examplary "m" and "b"
m = 0
b = 0

# now we will take our learning rate, in practical that is 0.01
learning_rate = 0.01
# Epochs is the number of iterations out loop will follow through
epochs = 1000
n = len(X)
for i in range(epochs):
    # now we can make predictions or better call this Y'
    Ydash = m * X + b

    # We will use the formula for derivation
    # derivative with respect to m:
    dm = (-2/n)*np.sum((Y - Ydash)*X)

    # NOw derivative with respect to b
    db = (-2/n)*np.sum(Y - Ydash)
    # A question: why are we not multiplying X with Y - prediction
    # Ans: because there is no X multiplying with b, unlike m*X

    # now that we have taken derivatives, we will put that in formula of gradient descent
    m = m - learning_rate * dm   
    b = b - learning_rate * db
    # we shall get the minimized version of J(0)

    #we can implement a cost function here too to see the progress
    cost = np.mean(Y - Ydash)
    if i % 100 == 0:
        print(cost)


print("\n\nslope : ", m)
print("b :", b)