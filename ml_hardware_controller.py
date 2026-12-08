import tkinter as tk
import joblib
import pandas as pd
import numpy as np


# ==============================
# LOAD ML MODEL
# ==============================

model = joblib.load("ml_core/ensemble_model.pkl")

rf = model["rf"]
xgb = model["xgb"]
meta = model["meta"]
features = model["features"]


# ==============================
# LOAD TRAFFIC DATA
# ==============================

data = pd.read_csv("ml_core/live_stream_demo.csv")

current_row = 0
normal_count = 0
attack_count = 0
running = False


# ==============================
# CREATE WINDOW
# ==============================

window = tk.Tk()
window.title("ML-NIDS Virtual Hardware")
window.geometry("600x700")


title = tk.Label(
    window,
    text="ML-NIDS VIRTUAL HARDWARE",
    font=("Arial", 26, "bold")
)
title.pack(pady=20)


# ==============================
# LED
# ==============================

led = tk.Canvas(window, width=180, height=180)
led.pack()

led_circle = led.create_oval(
    30, 30, 150, 150,
    fill="gray"
)


# ==============================
# STATUS
# ==============================

status = tk.Label(
    window,
    text="READY",
    font=("Arial", 24, "bold")
)
status.pack(pady=15)


buzzer = tk.Label(
    window,
    text="🔇 Buzzer: OFF",
    font=("Arial", 18)
)
buzzer.pack(pady=5)


# ==============================
# COUNTERS
# ==============================

traffic_label = tk.Label(
    window,
    text="Traffic: 0 / 1000",
    font=("Arial", 16)
)
traffic_label.pack(pady=5)


normal_label = tk.Label(
    window,
    text="Normal: 0",
    font=("Arial", 16)
)
normal_label.pack(pady=5)


attack_label = tk.Label(
    window,
    text="Attacks: 0",
    font=("Arial", 16)
)
attack_label.pack(pady=5)


# ==============================
# PROCESS TRAFFIC
# ==============================

def process_traffic():

    global current_row
    global normal_count
    global attack_count
    global running

    if not running:
        return

    if current_row >= len(data):

        running = False

        status.config(
            text="SIMULATION FINISHED"
        )

        buzzer.config(
            text="🔇 Buzzer: OFF"
        )

        return

    # Get one traffic record
    row = data.iloc[[current_row]]

    # Select the 40 model features
    X = row[features]

    # Random Forest
    rf_probability = rf.predict_proba(X)[:, 1]

    # XGBoost
    xgb_probability = xgb.predict_proba(X)[:, 1]

    # Meta learner
    meta_input = np.column_stack(
        (rf_probability, xgb_probability)
    )

    prediction = meta.predict(meta_input)[0]


    # ==============================
    # NORMAL
    # ==============================

    if prediction == 0:

        normal_count += 1

        led.itemconfig(
            led_circle,
            fill="green"
        )

        status.config(
            text="NORMAL TRAFFIC"
        )

        buzzer.config(
            text="🔇 Buzzer: OFF"
        )


    # ==============================
    # ATTACK
    # ==============================

    else:

        attack_count += 1

        led.itemconfig(
            led_circle,
            fill="red"
        )

        status.config(
            text="🚨 ATTACK DETECTED"
        )

        buzzer.config(
            text="🔊 Buzzer: ON"
        )


    # Update counters

    traffic_label.config(
        text=f"Traffic: {current_row + 1} / {len(data)}"
    )

    normal_label.config(
        text=f"Normal: {normal_count}"
    )

    attack_label.config(
        text=f"Attacks: {attack_count}"
    )


    current_row += 1

    # Next traffic after 1 second
    window.after(1000, process_traffic)


# ==============================
# START
# ==============================

def start_simulation():

    global running

    if not running:

        running = True

        process_traffic()


# ==============================
# STOP
# ==============================

def stop_simulation():

    global running

    running = False

    status.config(
        text="SIMULATION STOPPED"
    )

    buzzer.config(
        text="🔇 Buzzer: OFF"
    )


# ==============================
# BUTTONS
# ==============================

start_button = tk.Button(
    window,
    text="START SIMULATION",
    command=start_simulation,
    font=("Arial", 18, "bold"),
    width=20
)
start_button.pack(pady=15)


stop_button = tk.Button(
    window,
    text="STOP SIMULATION",
    command=stop_simulation,
    font=("Arial", 18, "bold"),
    width=20
)
stop_button.pack(pady=5)


# ==============================
# START WINDOW
# ==============================

window.mainloop()