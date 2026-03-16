
import turtle
from pickle import GLOBAL

import pandas

screen = turtle.Screen()
screen.title("U.S States Game")
image = "./blank_states_img.gif"
# screen.addshape(image)
# turtle.shape(image)
screen.setup(width=725,height=491)
screen.bgpic(image)
screen.listen()
turtle.penup()
turtle.hideturtle()

states_data = pandas.read_csv("./50_states.csv")

states = states_data["state"].tolist()

user_guesses = []




while len(user_guesses) < 50:

    state_guess = screen.textinput(title=f"{len(user_guesses)}/50 Guess a State", prompt="").title()
    if state_guess == "Exit":
        break
    if state_guess in states_data["state"].tolist() and not state_guess in user_guesses:
        user_guesses.append(state_guess)
        state = states_data[states_data.state == state_guess]
        # x_value = state.x.item()
        # y_value = state.y.item()
        # turtle.goto(x_value,y_value)

        # turtle.goto(state.x[state.index[0]],state.y[state.index[0]])
        turtle.goto(state.x.item(), state.y.item())
        turtle.write(f"{state.state.item()}")



print(f"You guessed {len(user_guesses)}/50 states in US")

for state in user_guesses:
    states.remove(state)

remain_states = {"remain_states":states}

pandas.DataFrame(remain_states).to_csv("remain_states.csv")

screen.mainloop()