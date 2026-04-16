import tkinter as tk
import random


BG = "#121212"
CARD = "#1E1E1E"
ACCENT = "#00ADB5"
TEXT = "#EEEEEE"
BTN = "#393E46"


def game_win(user, computer):
    if user == computer:
        return "Draw"

    if (user == "s" and computer == "w") or \
       (user == "w" and computer == "g") or \
       (user == "g" and computer == "s"):
        return "Win"
    else:
        return "Lose"


user_score = 0
comp_score = 0


def play(user_choice):
    global user_score, comp_score

    choices = ["s", "w", "g"]
    computer = random.choice(choices)

    result = game_win(user_choice, computer)

    
    user_label.config(text=f"You: {emoji(user_choice)}")
    comp_label.config(text=f"Computer: {emoji(computer)}")

    if result == "Win":
        user_score += 1
        result_label.config(text="🎉 You Win!", fg="#4CAF50")
    elif result == "Lose":
        comp_score += 1
        result_label.config(text="😢 You Lose!", fg="#F44336")
    else:
        result_label.config(text="😐 Draw", fg="#FFC107")

    score_label.config(text=f"{user_score}  :  {comp_score}")


def emoji(choice):
    return {"s": "🐍", "w": "💧", "g": "🔫"}[choice]


root = tk.Tk()
root.title("Snake Water Gun")
root.geometry("400x500")
root.configure(bg=BG)


title = tk.Label(root, text="Snake Water Gun", font=("Segoe UI", 20, "bold"),
                 bg=BG, fg=TEXT)
title.pack(pady=15)


score_label = tk.Label(root, text="0  :  0", font=("Segoe UI", 18),
                       bg=BG, fg=ACCENT)
score_label.pack(pady=10)


card = tk.Frame(root, bg=CARD, bd=0)
card.pack(pady=20, padx=20, fill="both", expand=True)


user_label = tk.Label(card, text="You: ?", font=("Segoe UI", 14),
                      bg=CARD, fg=TEXT)
user_label.pack(pady=10)

comp_label = tk.Label(card, text="Computer: ?", font=("Segoe UI", 14),
                      bg=CARD, fg=TEXT)
comp_label.pack(pady=10)


result_label = tk.Label(card, text="", font=("Segoe UI", 16, "bold"),
                        bg=CARD)
result_label.pack(pady=15)


btn_frame = tk.Frame(root, bg=BG)
btn_frame.pack(pady=20)

def create_btn(text, choice):
    return tk.Button(
        btn_frame,
        text=text,
        font=("Segoe UI", 12, "bold"),
        bg=BTN,
        fg=TEXT,
        activebackground=ACCENT,
        activeforeground="white",
        bd=0,
        width=10,
        height=2,
        command=lambda: play(choice)
    )

btn_s = create_btn("🐍 Snake", "s")
btn_s.grid(row=0, column=0, padx=8)

btn_w = create_btn("💧 Water", "w")
btn_w.grid(row=0, column=1, padx=8)

btn_g = create_btn("🔫 Gun", "g")
btn_g.grid(row=0, column=2, padx=8)


root.mainloop()