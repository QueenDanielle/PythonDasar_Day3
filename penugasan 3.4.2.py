import turtle as t

# Setup layar
t.setup(600, 600)
t.bgcolor("pink")
t.speed(0)
t.width(3)

# Fungsi gambar love
def draw_love(size, color):
    t.color(color)
    t.fillcolor(color)
    t.begin_fill()
    t.left(140)
    t.forward(size)
    t.circle(-size/2, 200)
    t.left(120)
    t.circle(-size/2, 200)
    t.forward(size)
    t.end_fill()
    t.setheading(0)

# Ukuran love
size = 180

# Bayangan (shadow)
t.penup()
t.goto(12, -112)   # geser sedikit
t.pendown()
draw_love(size, "#b30000")  # merah tua (bayangan)

# Love utama
t.penup()
t.goto(0, -100)
t.pendown()
draw_love(size, "red")

t.hideturtle()
t.done()
