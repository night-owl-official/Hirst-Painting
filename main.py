import random
from turtle import Turtle, Screen
import colorgram


def get_color_list():
    return [tuple(c.rgb) for c in colorgram.extract("images/hirst_painting.jpg", 10)]


def get_starting_point(margin=20):
    start_x = -turtle_screen.window_width() / 2 + margin
    start_y = -turtle_screen.window_height() / 2 + margin

    return start_x, start_y


def draw_hirst_painting():
    colors = get_color_list()

    turtle.penup()
    start_x, start_y = get_starting_point(30)
    turtle.goto(start_x, start_y)

    dot_gap = 50
    dots_per_row = turtle_screen.window_width() // dot_gap
    dots_per_column = turtle_screen.window_height() // dot_gap
    last_row_position_x, last_row_position_y = turtle.position()
    for i in range(dots_per_column):
        if (i + 1) % 2 == 0:
            turtle.setheading(180)
        else:
            turtle.setheading(0)

        for _ in range(dots_per_row):
            turtle.dot(30, random.choice(colors))
            last_row_position_x, last_row_position_y = turtle.position()
            turtle.forward(dot_gap)


        turtle.goto(last_row_position_x, last_row_position_y + dot_gap)


if __name__ == "__main__":
    turtle = Turtle()
    turtle_screen = Screen()
    turtle_screen.title("Hirst Painting")
    turtle_screen.colormode(255)
    turtle.speed("fastest")
    turtle.hideturtle()

    draw_hirst_painting()

    turtle.screen.mainloop()