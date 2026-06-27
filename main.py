# main.py - Visual representation of Git branches
import turtle

def draw_branching_diagram():
    screen = turtle.Screen()
    screen.bgcolor("white")
    screen.title("Git Branching Diagram - 5 Branches")
    
    t = turtle.Turtle()
    t.speed(0)
    t.pensize(3)
    
    # Main branch - trunk
    t.penup()
    t.goto(-200, -150)
    t.pendown()
    t.color("black")
    t.goto(200, -150)
    t.write(" main ", font=("Arial", 12, "bold"))
    
    # 5 feature branches
    branches = [
        ("feature/login", "red", -150),
        ("feature/ui", "blue", -75), 
        ("bugfix/header", "green", 0),
        ("hotfix/crash", "orange", 75),
        ("release/v1.0", "purple", 150)
    ]
    
    for name, color, x in branches:
        t.penup()
        t.goto(x, -150)
        t.pendown()
        t.color(color)
        t.left(45)
        t.forward(100)
        t.right(45)
        t.write(f" {name} ", font=("Arial", 10, "normal"))
        t.penup()
        t.goto(x, -150)
        t.setheading(0)
    
    # Add title
    t.penup()
    t.goto(-100, 100)
    t.color("black")
    t.write("Git Branching: 1 main + 5 feature branches", font=("Arial", 14, "bold"))
    
    screen.exitonclick()

if __name__ == "__main__":
    draw_branching_diagram()
