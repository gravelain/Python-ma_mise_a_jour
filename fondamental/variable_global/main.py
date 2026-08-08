a = 5

def ma_function():
    global a
    a += 1
    print("Inside function, a =", a)

ma_function()
ma_function()