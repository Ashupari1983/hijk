import turtle

turtle.Screen().title("Turtle")
turtle.Screen().setup(500,700)

pen = turtle.Turtle()

for i in range (3):
    pen.forward(100)
    pen.left(120)

pen.up()
pen.forward(200)
pen.down()

for i in range (4):
    pen.forward(100)
    pen.left(90)

pen.up()
pen.forward(200)
pen.down()

pen.forward(200)
pen.right(90)
pen.forward(100)
pen.right(90)
pen.forward(200)
pen.right(90)
pen.forward(100)

pen.up()
pen.forward(80)
pen.down()
for i in range(5):
    pen.forward(60)
    pen.left(72)

pen.up()
pen.backward(200)
pen.right(90)
pen.forward(120)
pen.left(90)
pen.down()
for i in range(6):
    pen.forward(60)
    pen.left(60)

pen.up()
pen.forward(120)
pen.down()
for i in range(8):
    pen.forward(60)
    pen.left(45)
turtle.done()