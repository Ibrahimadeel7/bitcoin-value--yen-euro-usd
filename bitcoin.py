import requests
import tkinter as tk
from datetime import datetime

# ---------- FUNCTION ----------


def track_bitcoin():
    try:
        url = "https://min-api.cryptocompare.com/data/price?fsym=BTC&tsyms=USD,JPY,EUR"
        response = requests.get(url, timeout=5).json()

        usd = response["USD"]
        jpy = response["JPY"]
        eur = response["EUR"]

        time = datetime.now().strftime("%H:%M:%S")

        usd_label.config(text=f"${usd:,}")
        jpy_label.config(text=f"¥{jpy:,}")
        eur_label.config(text=f"€{eur:,}")

        status_label.config(text=f"Last Updated • {time}", fg="#8b949e")

    except Exception:
        status_label.config(text="⚠ Failed to fetch data", fg="red")

    root.after(10000, track_bitcoin)


# ---------- WINDOW ----------
root = tk.Tk()
root.title("₿ Bitcoin Tracker")
root.geometry("420x520")
root.config(bg="#0d1117")
root.resizable(False, False)

# ---------- FONTS ----------
title_font = ("Consolas", 26, "bold")
label_font = ("Consolas", 14)
price_font = ("Consolas", 22, "bold")
status_font = ("Consolas", 10)

# ---------- TITLE ----------
title = tk.Label(
    root,
    text="₿ BITCOIN PRICE",
    font=title_font,
    bg="#0d1117",
    fg="#f2a900"
)
title.pack(pady=20)

#    CARD
card = tk.Frame(root, bg="#161b22", bd=0)
card.pack(padx=30, pady=10, fill="both", expand=True)


def price_row(parent, text, color):
    frame = tk.Frame(parent, bg="#161b22")
    frame.pack(pady=15)

    label = tk.Label(frame, text=text, font=label_font,
                     bg="#161b22", fg="#8b949e")
    label.pack()

    price = tk.Label(frame, text="---", font=price_font,
                     bg="#161b22", fg=color)
    price.pack()

    return price


usd_label = price_row(card, "USD", "#00ff99")
jpy_label = price_row(card, "JPY", "#58a6ff")
eur_label = price_row(card, "EUR", "#ff7b72")

#    STATUS
status_label = tk.Label(
    root,
    text="Loading...",
    font=status_font,
    bg="#0d1117",
    fg="#8b949e"
)
status_label.pack(pady=15)


track_bitcoin()
root.mainloop()
