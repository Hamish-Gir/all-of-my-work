import math
Y = [2,4,6,8,10]
X = [1,2,3,4,5]
w = 0
b = 0
for i in range(400000):
    idx = 0
    gradw = 0
    gradb = 0
    RAW_ERROR = []
    
    for k in range(len(Y)):
        guess = w * X[idx] + b
        error = guess - Y[idx]
        RAW_ERROR.append(error)
        idx += 1
        
    idx = 0
    for k in range(len(RAW_ERROR)):
        gradw += X[idx] * RAW_ERROR[idx] 
        idx += 1
    gradw = (2 / len(RAW_ERROR)) * gradw
    
    idx = 0
    for k in range(len(RAW_ERROR)):
        gradb += RAW_ERROR[idx] 
        idx += 1
    gradb = (2 / len(RAW_ERROR)) * gradb
    b = b - 0.0001 * gradb
    w = w - 0.0001 * gradw

print(f'{round(b, 2)}, {round(w, 2)}')
test = int(input("enter a value for X: "))
print(f'is your number {round((w*test + b), 2)}')