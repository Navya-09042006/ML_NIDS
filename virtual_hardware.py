import tkinter as tk

# Create window
window = tk.Tk()
window.title("ML-NIDS Virtual Hardware")
window.geometry("500x500")

# Title
title = tk.Label(
    window,
    text="ML-NIDS Virtual Hardware",
    font=("Arial", 24, "bold")
)
title.pack(pady=20)

# LED
led = tk.Canvas(window, width=150, height=150)
led.pack()

led_circle = led.create_oval(
    25, 25, 125, 125,
    fill="gray"
)

# Status
status = tk.Label(
    window,
    text="Waiting...",
    font=("Arial", 20, "bold")
)
status.pack(pady=20)

# Buzzer
buzzer = tk.Label(
    window,
    text="🔇 Buzzer: OFF",
    font=("Arial", 18)
)
buzzer.pack(pady=10)


def normal():
    led.itemconfig(led_circle, fill="green")
    status.config(text="NORMAL TRAFFIC")
    buzzer.config(text="🔇 Buzzer: OFF")


def attack():
    led.itemconfig(led_circle, fill="red")
    status.config(text="ATTACK DETECTED")
    buzzer.config(text="🔊 Buzzer: ON")


# Buttons
normal_button = tk.Button(
    window,
    text="NORMAL",
    command=normal,
    font=("Arial", 16),
    width=15
)
normal_button.pack(pady=10)

attack_button = tk.Button(
    window,
    text="ATTACK",
    command=attack,
    font=("Arial", 16),
    width=15
)
attack_button.pack(pady=10)

# Start window
window.mainloop()