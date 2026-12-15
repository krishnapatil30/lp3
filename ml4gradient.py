# Initialize parameters
cur_x = 2
rate = 0.01
precision = 0.000001
previous_step_size = 1
max_iters = 10000
iters = 0

# Function and its derivative
f = lambda x: (x + 3)**2
df = lambda x: 2 * (x + 3)

# Gradient Descent
while previous_step_size > precision and iters < max_iters:
    prev_x = cur_x
    cur_x = cur_x - rate * df(prev_x)

    previous_step_size = abs(cur_x - prev_x)
    iters += 1

print("The local minimum occurs at", cur_x)
print("Minimum value is", f(cur_x))
Your Gradient Descent code is syntactically and logically correct. It finds the minimum of the function \(f(x)=(x+3)^2\), which occurs at \(x=-3\).
1. This program implements the Gradient Descent algorithm to find the minimum of a mathematical function.
2. It initializes the starting value, learning rate, precision and maximum number of iterations.
3. It calculates the derivative of the function and updates the current value using the Gradient Descent formula.
4. It repeats the process until the required precision is achieved and displays the minimum point and minimum value.
