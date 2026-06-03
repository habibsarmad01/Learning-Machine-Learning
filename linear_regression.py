import numpy as np

# We are building pizza price prediction
# using linear regression

# Regression: predicting output from given values.
# First we have data

# Diameter of pizza
X = np.array([8,10,12])
# X = np.array([2104, 1416, 1534, 852])
# Prices of these pizzas
Y = np.array([10,13,16])
# Y = np.array([400_000,232_000,315_000,178_000])

# Formula of linear Regression : (Y = mx + b)

# I will use least sqaure method for calculating 

# Calculating m : sum of product of deviations/ sum of square of diaviation of X

# Step 1: finding Mean of X,Y
mean_X = X.mean()
mean_Y = Y.mean()

# Step 2: finding sum of product of deviation
# deviation : x - mean_x
deviation_X = np.array(X - mean_X)
deviation_Y = np.array(Y - mean_Y)
#  Now that we have deviations, we will add and multiply them(deviationX and deviationY)
sum_of_product_of_deviations = deviation_X.dot(deviation_Y)

# Step 3: finding sum of square of deviation X
square_of_deviationX = deviation_X**2
sum_of_square_of_deviationX = square_of_deviationX.sum()

m = sum_of_product_of_deviations / sum_of_square_of_deviationX

# finding b : Mean of Y - (m * Mean of X)
b = mean_Y - (m * mean_X)

def predict(x):
    return (m*x + b)

x = int(input("Enter the diameter of Pizza : "))
print("Predicted Value : ", predict(x))