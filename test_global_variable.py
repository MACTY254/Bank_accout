
value = 20

def show_value():
    global value
    print(value)
    value_2 = 30
    value = value_2
    print(value)
show_value()
