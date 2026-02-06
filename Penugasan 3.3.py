import turtle

t = turtle.Turtle()
t.speed(3)
t.pensize(3)

# Ukuran bendera
lebar = 300
tinggi = 200

# Merah (atas)
t.penup()
t.goto(-lebar/2, tinggi/2)
t.pendown()
t.color("black", "red")  # outline hitam, isi merah
t.begin_fill()
for _ in range(2):
    t.forward(lebar)
    t.right(90)
    t.forward(tinggi/2)
    t.right(90)
t.end_fill()

# Putih (bawah)
t.penup()
t.goto(-lebar/2, 0)
t.pendown()
t.color("black", "white")  # outline hitam, isi putih
t.begin_fill()
for _ in range(2):
    t.forward(lebar)
    t.right(90)
    t.forward(tinggi/2)
    t.right(90)
t.end_fill()

t.hideturtle()
turtle.done()

