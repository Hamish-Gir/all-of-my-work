import math
Y = [0,0,0,0,0,1,1,1,1,1]
X = [1,2,3,4,5,6,7,8,9,10]
w = 0
b = 0
for i in range(400000):
    idx = 0
    gradw = 0
    gradb = 0
    RAW_ERROR = []
    
    for k in range(len(Y)):
        guess = 1 / (1 + math.e ** -(w * X[idx] + b))
        error = guess - Y[idx]
        RAW_ERROR.append(error)
        idx += 1
        
    idx = 0
    for k in range(len(RAW_ERROR)):
        gradw += X[idx] * RAW_ERROR[idx] 
        idx += 1
    gradw = (1 / len(RAW_ERROR)) * gradw
    
    idx = 0
    for k in range(len(RAW_ERROR)):
        gradb += RAW_ERROR[idx] 
        idx += 1
    gradb = (1 / len(RAW_ERROR)) * gradb
    b = b - 0.0001 * gradb
    w = w - 0.0001 * gradw

print(f'{round(b, 2)}, {round(w, 2)}')
test = float(input("enter a value for X: "))
if w*test + b > 0.5:
    print("the number is bigger than 5")
else:
    print("the number is smaller than 5")