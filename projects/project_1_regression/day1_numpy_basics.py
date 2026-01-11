
import numpy as np


x = np.array([1,2, 3, 4 ,5 ])
y = np.array([2, 4, 5, 4, 5])

w = 0
b = 0

lr = 0.01

y_hat = w * x + b

cost = np.mean((y - y_hat)**2)

grad_w = -2* np.mean(x * (y-y_hat))

for step in range(2000):
    if step % 100 == 0:
        print("step:", step)
        cost = np.mean((y - y_hat)**2)
        print(cost)
        
    y_hat = w * x + b
    grad_w = -2* np.mean(x *(y-y_hat))
    grad_b = -2 * np.mean(y-y_hat)
    w = w - lr * grad_w
    b = b - lr * grad_b

cost = np.mean((y - y_hat)**2)

print(cost)

print(w)
print(b)
print(y_hat)
print(y)









