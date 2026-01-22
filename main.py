import turtle as t
import random

screen = t.Screen()
screen.setup(width=600, height=600)

is_race_on = False
user_bet = screen.textinput(title="Make your bet", prompt="Which turtle will win the race? Enter a color: ")

colors = ["red", "orange", "yellow", "green", "blue", "purple"]
y_positions = [-70, -40, -10, 20, 50, 80 ]
all_turtles = []

for turtle_index in range(0, 6):
    new_turtle = t.Turtle(shape="turtle")
    new_turtle.color(colors[turtle_index])
    new_turtle.penup()
    new_turtle.goto(x=-280, y=y_positions[turtle_index])

    all_turtles.append(new_turtle)

if user_bet:
    is_race_on = True

while is_race_on:

    for turtle in all_turtles:
        if turtle.xcor() > 280:

            is_race_on = False
            winning_color = turtle.pencolor()

            if user_bet == winning_color:
                print(f"You've won, the {winning_color} turtle is the winning color!")
            else:
                print(f"You've lost, the {winning_color} turtle is the winning color!")

        rand_distance = random.randint(0, 10)
        turtle.forward(rand_distance)

t.mainloop()