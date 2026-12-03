
# Monte Carlo Simulation - Probability and Statistics
# Anjali Vallabhaneni ajv6262
# Fall 2026
#
# This simulation uses the Monte Carlo method to estimate the value of pi.

import random
import turtle

print("Monte Carlo Simulation:")

trials = int(input("How many trials do you want to run? "))
darts_per_trial = int(input("How many darts do you want to throw per trial? "))

total_pi_estimate = 0

# Set up the turtle graphics window
screen = turtle.Screen()
screen.title("Monte Carlo Simulation - Estimating Pi")
screen.setup(width=600, height=600)
screen.bgcolor("white")

pen = turtle.Turtle()
pen.speed(0)
pen.hideturtle()

# Draw the square
pen.penup()
pen.goto(-200, -200)
pen.pendown()
pen.color("black")
for _ in range(4):
    pen.forward(400)
    pen.left(90)

# Draw the circle
pen.penup()
pen.goto(0, -200)
pen.pendown()
pen.circle(200)

# Draw the random darts
for _ in range(trials):
    inside_count = 0

    for _ in range(darts_per_trial):
        x = random.uniform(-1, 1)
        y = random.uniform(-1, 1)

        # Convert coordinates to turtle screen coordinates
        screen_x = x * 200
        screen_y = y * 200

        pen.penup()
        pen.goto(screen_x, screen_y)

        if x**2 + y**2 <= 1:
            inside_count += 1
            pen.dot(10, "blue")
        else:
            pen.dot(10, "red")

    trial_pi_estimate = 4 * inside_count / darts_per_trial
    total_pi_estimate += trial_pi_estimate

average_pi = total_pi_estimate / trials

print("Average estimated value of pi:", average_pi)

# Display the final estimate on the graphics window
pen.penup()
pen.goto(0, -250)
pen.color("black")
pen.write(
    f"Estimated Pi: {average_pi:.4f}",
    align="center",
    font=("Arial", 14, "bold")
)

turtle.done()
