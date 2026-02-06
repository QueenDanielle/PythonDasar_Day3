import turtle as t

t.speed(10)
t.setup(800, 800)
t.tracer(10)
t.width(2)
t.bgcolor("pink")

for j in range(25):
    for i in range(15):
        # Gradasi putih ke biru
        blue_intensity = i / 14   # 0 → 1
        r = 1 - blue_intensity
        g = 1 - blue_intensity
        b = 1

        t.color(r, g, b)

        t.right(90)
        t.circle(200 - j*4, 90)
        t.left(90)
        t.circle(200 - j*4, 90)
        t.right(180)
        t.circle(50, 24)

t.hideturtle()
t.done()
