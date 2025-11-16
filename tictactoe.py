from tkinter import *
import random

x_wins = 0
o_wins = 0

def next_turn(row, column):
    global player, x_wins, o_wins
    if buttons[row][column]['text'] == "" and check_winner() is False:
        if player == players[0]:
            buttons[row][column]['text'] = player
            buttons[row][column].config(fg="#FF6B6B", font=('consolas', 40, 'bold'))
            if check_winner() is False:
                player = players[1]
                label.config(text=(players[1]+"'s Turn"), fg="#4ECDC4")
            elif check_winner() is True:
                label.config(text=(players[0]+" Wins!"), fg="#FF6B6B")
                x_wins += 1
                x_score_label.config(text="X: " + str(x_wins))
            elif check_winner() == "Tie":
                label.config(text="Draw!", fg="#FFE66D")
        else:
            buttons[row][column]['text'] = player
            buttons[row][column].config(fg="#4ECDC4", font=('consolas', 40, 'bold'))
            if check_winner() is False:
                player = players[0]
                label.config(text=(players[0]+"'s Turn"), fg="#FF6B6B")
            elif check_winner() is True:
                label.config(text=(players[1]+" Wins!"), fg="#4ECDC4")
                o_wins += 1
                o_score_label.config(text="O: " + str(o_wins))
            elif check_winner() == "Tie":
                label.config(text="Draw!", fg="#FFE66D")

def check_winner():
    for row in range(3):
        if buttons[row][0]['text'] == buttons[row][1]['text'] == buttons[row][2]['text'] != "":
            for i in range(3):
                buttons[row][i].config(bg="#95E1D3", relief="sunken")
            return True
    for column in range(3):
        if buttons[0][column]['text'] == buttons[1][column]['text'] == buttons[2][column]['text'] != "":
            for i in range(3):
                buttons[i][column].config(bg="#95E1D3", relief="sunken")
            return True
    if buttons[0][0]['text'] == buttons[1][1]['text'] == buttons[2][2]['text'] != "":
        buttons[0][0].config(bg="#95E1D3", relief="sunken")
        buttons[1][1].config(bg="#95E1D3", relief="sunken")
        buttons[2][2].config(bg="#95E1D3", relief="sunken")
        return True
    elif buttons[0][2]['text'] == buttons[1][1]['text'] == buttons[2][0]['text'] != "":
        buttons[0][2].config(bg="#95E1D3", relief="sunken")
        buttons[1][1].config(bg="#95E1D3", relief="sunken")
        buttons[2][0].config(bg="#95E1D3", relief="sunken")
        return True
    elif empty_spaces() is False:
        for row in range(3):
            for column in range(3):
                buttons[row][column].config(bg="#FFE66D")
        return "Tie"
    else:
        return False

def empty_spaces():
    spaces = 9
    for row in range(3):
        for column in range(3):
            if buttons[row][column]['text'] != "":
                spaces -= 1
    if spaces == 0:
        return False
    else:
        return True

def new_game():
    global player
    player = random.choice(players)
    label.config(text=player + "'s Turn", fg="#FF6B6B" if player == "x" else "#4ECDC4")
    for row in range(3):
        for column in range(3):
            buttons[row][column].config(text="", bg="#F7FFF7", fg="black", 
                                      relief="raised", font=('consolas', 40))

def on_enter(e, row, column):
    if buttons[row][column]['text'] == "" and check_winner() is False:
        buttons[row][column].config(bg="#E0F7FA")

def on_leave(e, row, column):
    if buttons[row][column]['text'] == "" and check_winner() is False:
        buttons[row][column].config(bg="#F7FFF7")

window = Tk()
window.title("Tic-Tac-Toe")
window.configure(bg="#2A2D34")
window.resizable(False, False)

colors = {
    "background": "#2A2D34",
    "primary": "#F7FFF7",
    "accent1": "#FF6B6B",
    "accent2": "#4ECDC4",
    "highlight": "#FFE66D"
}

players = ["X", "O"]
player = random.choice(players)

main_frame = Frame(window, bg=colors["background"])
main_frame.pack(padx=20, pady=20)

title_label = Label(main_frame, text="Tic-Tac-Toe", 
                   font=('consolas', 24, 'bold'), 
                   bg=colors["background"], 
                   fg=colors["primary"])
title_label.pack(pady=(0, 10))

label = Label(main_frame, text=player + "'s Turn", 
             font=('consolas', 18, 'bold'), 
             bg=colors["background"], 
             fg=colors["accent1"] if player == "x" else colors["accent2"])
label.pack(pady=(0, 15))

frame = Frame(main_frame, bg=colors["background"])
frame.pack(pady=10)

buttons = [[0,0,0], [0,0,0], [0,0,0]]

for row in range(3):
    for column in range(3):
        buttons[row][column] = Button(
            frame, 
            text="", 
            font=('consolas', 40),
            width=3, 
            height=1,
            bg=colors["primary"],
            fg="black",
            relief="raised",
            bd=3,
            command=lambda row=row, column=column: next_turn(row, column)
        )
        buttons[row][column].grid(
            row=row, 
            column=column, 
            padx=5, 
            pady=5, 
            ipadx=10, 
            ipady=10
        )
        
        buttons[row][column].bind("<Enter>", lambda e, row=row, col=column: on_enter(e, row, col))
        buttons[row][column].bind("<Leave>", lambda e, row=row, col=column: on_leave(e, row, col))

control_frame = Frame(main_frame, bg=colors["background"])
control_frame.pack(pady=20)

reset_button = Button(
    control_frame, 
    text="🔄 New Game", 
    font=('consolas', 16, 'bold'),
    command=new_game,
    bg=colors["accent2"],
    fg=colors["primary"],
    relief="raised",
    bd=2,
    padx=20,
    pady=10
)
reset_button.pack(side="left", padx=10)

exit_button = Button(
    control_frame,
    text="🚪 Exit",
    font=('consolas', 16, 'bold'),
    command=window.quit,
    bg=colors["accent1"],
    fg=colors["primary"],
    relief="raised",
    bd=2,
    padx=20,
    pady=10
)
exit_button.pack(side="left", padx=10)

score_frame = Frame(main_frame, bg=colors["background"])
score_frame.pack(pady=10)

x_score_label = Label(score_frame, text="X: 0", font=('consolas', 14), 
                     bg=colors["background"], fg=colors["accent1"])
x_score_label.pack(side="left", padx=20)

o_score_label = Label(score_frame, text="O: 0", font=('consolas', 14), 
                     bg=colors["background"], fg=colors["accent2"])
o_score_label.pack(side="left", padx=20)

window.mainloop()