from turtle import Turtle
import random


def get_random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return r, g, b


def draw_square():
    # Square
    for _ in range(4):
        turtle.forward(100)
        turtle.right(90)


def draw_dotted_line(line_length=50, dot_length=10):
    # Dotted line
    for _ in range(line_length):
        turtle.pendown()
        turtle.forward(dot_length)
        turtle.penup()
        turtle.forward(dot_length)


def draw_shape(num_sides):
    angle = 360 / num_sides

    for _ in range(num_sides):
        turtle.forward(100)
        turtle.right(angle)


def draw_mix_shapes(min_sides=3, max_sides=11):
    for shape_side_n in range(min_sides, max_sides):
        turtle.color(get_random_color())
        draw_shape(shape_side_n)


def draw_random_walk(walk_length=80, walk_path_width=10, walk_speed=10, walk_stride_length=30):
    turtle.pensize(walk_path_width)
    turtle.speed(walk_speed)
    turtle.hideturtle()

    directions = [0, 90, 180, 270]
    for _ in range(walk_length):
        turtle.color(get_random_color())
        turtle.setheading(random.choice(directions))
        turtle.forward(walk_stride_length)


def draw_spirograph(circle_radius=50, spiral_heading=10):
    turtle.speed("fastest")

    for _ in range(int(360 / spiral_heading)):
        turtle.color(get_random_color())
        turtle.circle(circle_radius)
        turtle.setheading(turtle.heading() + spiral_heading)


if __name__ == "__main__":
    turtle = Turtle()
    turtle.screen.colormode(255)

    draw_spirograph(70, 5)

    turtle.screen.mainloop()
