import math
import random
import tkinter as tk
from tkinter import messagebox
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# Konštantné otáčky vretena pre výpočet poľa hodnôt
OTACKY_N = 1000  # ot/min


def vypocitaj_vc(priemer_d, otacky_n=OTACKY_N):
    # Vzorec pre výpočet reznej rýchlosti: vc = (pi * D * n) / 1000
    return (math.pi * priemer_d * otacky_n) / 1000


def generuj_a_vykresli():
    # 1. Generovanie poľa 50 náhodných hodnôt priemeru D [mm]
    vstupne_d = [round(random.uniform(10, 100), 2) for _ in range(50)]

    # 2. Práca s poľom: zoradenie, minimum, maximum a priemer
    vstupne_d.sort()
    min_d = min(vstupne_d)
    max_d = max(vstupne_d)
    priemer_d = sum(vstupne_d) / len(vstupne_d)

    # 3. Výpočet reznej rýchlosti vc pre všetky hodnoty v poli
    vypocitane_vc = [round(vypocitaj_vc(d), 2) for d in vstupne_d]
    priemer_vc = sum(vypocitane_vc) / len(vypocitane_vc)

    # Aktualizácia textu štatistiky v okne
    stat_text = (
        f"Počet hodnôt: {len(vstupne_d)} (zoradené vzostupne) | Otáčky n = {OTACKY_N} ot/min\n"
        f"Priemer D [mm] -> Min: {min_d:.2f} | Max: {max_d:.2f} | Priemer: {priemer_d:.2f}\n"
        f"Rezná rýchlosť vc [m/min] -> Min: {min(vypocitane_vc):.2f} | "
        f"Max: {max(vypocitane_vc):.2f} | Priemer: {priemer_vc:.2f}"
    )
    label_statistika.config(text=stat_text)

    # 4. Vykreslenie pôvodných aj vypočítaných hodnôt do jedného grafu
    ax.clear()
    indexy = list(range(1, 51))
    ax.plot(indexy, vstupne_d, label="Vstupné hodnoty: Priemer D [mm]", color="#2b6cb0", linewidth=2)
    ax.plot(indexy, vypocitane_vc, label="Vypočítané hodnoty: vc [m/min]", color="#c53030", linewidth=2)
    ax.set_title("Porovnanie vstupných (D) a vypočítaných hodnôt (vc)")
    ax.set_xlabel("Poradie hodnoty (zoradené od najmenšej)")
    ax.set_ylabel("Hodnota")
    ax.legend()
    ax.grid(True, linestyle="--", alpha=0.6)
    canvas.draw()


def vypocitaj_vlastne_cislo():
    # Výpočet vzorca pre ľubovoľné číslo zadané používateľom
    text = entry_priemer.get().replace(",", ".").strip()
    try:
        d = float(text)
        if d <= 0:
            messagebox.showerror("Chyba", "Hodnota priemeru D musí byť väčšia ako 0!")
            return
        vc = vypocitaj_vc(d)
        label_vysledok.config(
            text=f"Pre D = {d:.2f} mm (pri n = {OTACKY_N} ot/min) je vc = {vc:.2f} m/min"
        )
    except ValueError:
        messagebox.showerror("Chyba", "Zadajte prosím platné číslo!")


# Vytvorenie hlavného okna aplikácie (Tkinter)
root = tk.Tk()
root.title("Zadanie 2 - Výpočet reznej rýchlosti (vc) | Artur Holovnov")
root.geometry("880x660")
root.configure(bg="#fbeee6")

# Nadpis aplikácie
label_nadpis = tk.Label(
    root,
    text="Výpočet reznej rýchlosti: vc = (π · D · n) / 1000",
    font=("Segoe UI", 14, "bold"),
    bg="#fbeee6",
    fg="#222222",
)
label_nadpis.pack(pady=(12, 6))

# Zobrazenie štatistiky pre 50 hodnôt
label_statistika = tk.Label(
    root,
    text="",
    font=("Segoe UI", 10),
    bg="#ffffff",
    fg="#333333",
    relief="solid",
    bd=1,
    padx=12,
    pady=8,
    justify="left",
)
label_statistika.pack(fill="x", padx=20, pady=5)

# Vstupný panel (input a tlačidlá)
frame_vstup = tk.Frame(root, bg="#fbeee6")
frame_vstup.pack(pady=8)

tk.Label(
    frame_vstup,
    text="Zadajte vlastný priemer D [mm]:",
    font=("Segoe UI", 10, "bold"),
    bg="#fbeee6",
).grid(row=0, column=0, padx=5)

entry_priemer = tk.Entry(frame_vstup, width=15, font=("Segoe UI", 10))
entry_priemer.grid(row=0, column=1, padx=5)
entry_priemer.insert(0, "50")

btn_vypocitat = tk.Button(
    frame_vstup,
    text="Vypočítať vc",
    command=vypocitaj_vlastne_cislo,
    bg="#1f5133",
    fg="white",
    font=("Segoe UI", 10, "bold"),
    padx=12,
    pady=3,
)
btn_vypocitat.grid(row=0, column=2, padx=6)

btn_nove_data = tk.Button(
    frame_vstup,
    text="Vygenerovať nových 50 hodnôt",
    command=generuj_a_vykresli,
    bg="#7f1d1d",
    fg="white",
    font=("Segoe UI", 10, "bold"),
    padx=12,
    pady=3,
)
btn_nove_data.grid(row=0, column=3, padx=6)

# Výsledok pre zadané číslo
label_vysledok = tk.Label(
    root,
    text="Zadajte číslo a kliknite na 'Vypočítať vc'",
    font=("Segoe UI", 11, "bold"),
    bg="#fbeee6",
    fg="#1f5133",
)
label_vysledok.pack(pady=4)

# Vloženie grafu Matplotlib do okna Tkinter
fig = Figure(figsize=(8, 4), dpi=100)
ax = fig.add_subplot(111)
canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().pack(fill="both", expand=True, padx=20, pady=(5, 15))

# Spustenie počiatočného výpočtu a vykreslenia grafu
generuj_a_vykresli()
vypocitaj_vlastne_cislo()

root.mainloop()