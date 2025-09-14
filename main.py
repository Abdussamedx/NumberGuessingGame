import tkinter as tk
import random


secret_number = random.randint(1, 100)

def check_answer():
    try:
        guess = int(entry.get())
    except ValueError:
        result_label.config(text="Lütfen geçerli bir sayı gir!")
        return

    if guess < secret_number:
        result_label.config(text="Daha büyük bir sayı dene 📈")
    elif guess > secret_number:
        result_label.config(text="Daha küçük bir sayı dene 📉")
    else:
        result_label.config(text=f"Tebrikler! 🎉 Sayıyı buldun: {secret_number}")

def reset_game():
    global secret_number
    secret_number = random.randint(1, 100)
    result_label.config(text="Yeni oyun başladı! 1 ile 100 arasında tahmin et.")
    entry.delete(0, tk.END)

root = tk.Tk()
root.geometry("400x400")
root.title("Numara Tahmin Oyunu")

title_label = tk.Label(root, text="1 ile 100 arasında sayıyı tahmin et!", font=("Arial", 12))
title_label.pack(pady=10)

entry = tk.Entry(root, font=("Arial", 12))
entry.pack()

guess_button = tk.Button(root, text="Tahmin Et", command=check_answer, font=("Arial", 12))
guess_button.pack(pady=5)

result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack()

reset_button = tk.Button(root, text="Yeni Oyun", command=reset_game, font=("Arial", 12))
reset_button.pack(pady=5)

root.mainloop()