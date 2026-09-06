
shape("turtle")

def tree(i):
    if i<10:
        return
    else:
        forward(i)
        color("orange")
        circle(2)
        color("brown")