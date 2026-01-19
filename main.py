import time
import tkinter as tk
import serial
from random import choices
import threading

possibilities = [
    "Buy a property",
    "Buy a property",
    "Buy a property",
    "Buy a property",
    "Buy a property",
    "Buy a property",
    "Buy a property",
    "Claim 100$",
    "Claim 100$",
    "Claim 100$",
    "Claim 100$",
    "Claim 500$",
    "Claim 500$",
    "Steal 1 property",
    "Steal 1 property",
    "Steal 3 Properties",
    "Buy 3 Properties",
    "Buy 3 Properties",
    "Lose 100$",
    "Lose 100$",
    "Lose 100$",
    "Swap Hands",
    "Burn 3 opponent's properties",
    "Burn 1 opponent's properties",
    "Burn 1 opponent's properties",
    "Pick 3 cards from burn pile", 
]

money = {
    1: 0,
    2: 0
}

moneyLabels: dict[int, tk.Label] = {}

ser = serial.Serial('/dev/ttyACM0', baudrate=115200)
print(ser.name)

def write_to_arduino(out: str):
    print('SERIAL MONITOR BEGIN')
    print(out + "\n")
    print('SERIAL MONITOR END')
    ser.write(out.encode())
    ser.flush()
    

screen = tk.Tk()
screen.title('Techmania')

def add_money(player: int, amount: int):
    money[player] += amount
    moneyLabels[player].config(text = f"Amount: {money[player]}")

    print('add', player, amount)

def sub_money(player: int, amount: int):
    money[player] -= amount
    moneyLabels[player].config(text = f"Amount: {money[player]}")
    print('sub', player, amount)

player1Frame = tk.Frame(screen)

player1Label = tk.Label(player1Frame, text='Player 1')
player1Label.pack()

player1MoneyLabel = tk.Label(player1Frame, text='Money: 0')
player1MoneyLabel.pack()
moneyLabels[1] = player1MoneyLabel

amount1 = tk.Entry(player1Frame)
amount1.pack()

def add_money_player1():
    try:
        add_money(1, int(amount1.get()))
        amount1.delete(0, tk.END)
    except:
        print("incorrect, input")

def sub_money_player1():
    try:
        sub_money(1, int(amount1.get()))
        amount1.delete(0, tk.END)
    except:
        print("incorrect input")

addButton1 = tk.Button(player1Frame, text='Add', command=add_money_player1)
addButton1.pack()

subButton1 = tk.Button(player1Frame, text='Sub', command=sub_money_player1)
subButton1.pack()

player2Frame = tk.Frame(screen)

player2Label = tk.Label(player2Frame, text='Player 2')
player2Label.pack()

player2MoneyLabel = tk.Label(player2Frame, text='Money: 0')
player2MoneyLabel.pack()
moneyLabels[2] = player2MoneyLabel

amount2 = tk.Entry(player2Frame)
amount2.pack()

def add_money_player2():
    try:
        add_money(2, int(amount2.get()))
        amount2.delete(0, tk.END)
    except:
        print("incorrect, input")

def sub_money_player2():
    try:
        sub_money(2, int(amount2.get()))
        amount2.delete(0, tk.END)
    except:
        print("incorrect, input")

addButton2 = tk.Button(player2Frame, text='Add', command=add_money_player2)
addButton2.pack()

subButton2 = tk.Button(player2Frame, text='Sub', command=sub_money_player2)
subButton2.pack()

player1Frame.grid(column=1, row=1, padx=100)
player2Frame.grid(column=2, row=1, padx=100)

def nextTurn():
    nextButton.config(state=tk.DISABLED)
    th = threading.Thread(target=lambda: write_to_arduino('turn'))
    th.start()
    nextButton.config(state=tk.ACTIVE)

# next turn button
nextButton = tk.Button(screen, text='Next Turn', command=nextTurn)
nextButton.grid()

rollLabel = tk.Label(screen, text="Press roll to roll")
rollLabel.grid(pady=20)

rollButton = tk.Button(screen, text="Roll", command=lambda: rollLabel.config(text=',  '.join(choices(possibilities, k=3))))
rollButton.grid()

screen.mainloop()

ser.close()