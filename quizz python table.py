import tkinter as tk
from tkinter import messagebox
import random
import os

# ----------------------------
# Variables globales
# ----------------------------

score = 0
temps_restant = 60
a = 0
b = 0
pseudo = ""

# ----------------------------
# Sauvegarde du record
# ----------------------------

def charger_record():
    if os.path.exists("record.txt"):
        with open("record.txt", "r") as f:
            try:
                return int(f.read())
            except:
                return 0
    return 0

def sauvegarder_record():
    global score

    record = charger_record()

    if score > record:
        with open("record.txt", "w") as f:
            f.write(str(score))

        record_label.config(
            text=f"🥇 Record : {score}"
        )

# ----------------------------
# Chronomètre
# ----------------------------

def chrono():
    global temps_restant

    timer_label.config(
        text=f"⏱ Temps : {temps_restant}s"
    )

    if temps_restant > 0:
        temps_restant -= 1
        fenetre.after(1000, chrono)

    else:
        # Arrêt de la partie
        btn_valider.config(state="disabled")
        reponse_entry.config(state="disabled")

        question_label.config(
            text="⏰ TEMPS ÉCOULÉ !"
        )

        resultat_label.config(
            text="[ TEMPS ÉCOULÉ ]",
            fg="red",
            font=("Arial", 18, "bold")
        )

        messagebox.showinfo(
            "Fin de partie",
            f"⏰ Temps écoulé !\n\nScore final : {score}"
        )

        sauvegarder_record()

# ----------------------------
# Questions
# ----------------------------

def nouvelle_question():
    global a, b

    niveau = niveau_var.get()

    if niveau == "Facile":
        a = random.randint(2, 5)
        b = random.randint(2, 5)

    elif niveau == "Moyen":
        a = random.randint(2, 9)
        b = random.randint(2, 9)

    else:
        a = random.randint(5, 12)
        b = random.randint(5, 12)

    question_label.config(
        text=f"{a} × {b} = ?"
    )

    reponse_entry.delete(0, tk.END)

# ----------------------------
# Vérification
# ----------------------------

def verifier():
    global score

    try:
        rep = int(reponse_entry.get())

        if rep == a * b:

            score += 1

            resultat_label.config(
                text="✅ Bonne réponse !",
                fg="lime"
            )

        else:

            resultat_label.config(
                text=f"❌ Faux ! Réponse : {a*b}",
                fg="red"
            )

        score_label.config(
            text=f"🏆 Score : {score}"
        )

        nouvelle_question()

    except:
        messagebox.showwarning(
            "Erreur",
            "Entre un nombre."
        )

# ----------------------------
# Commencer
# ----------------------------

def commencer():
    global pseudo
    global temps_restant

    pseudo = prenom_entry.get().strip()

    if pseudo == "":
        messagebox.showwarning(
            "Erreur",
            "Entre ton prénom."
        )
        return

    connexion_frame.pack_forget()

    quiz_frame.pack(fill="both", expand=True)

    bienvenue_label.config(
        text=f"Bienvenue {pseudo} 👋"
    )

    temps_restant = 30

    chrono()
    nouvelle_question()

# ----------------------------
# Rejouer
# ----------------------------

def rejouer():
    global score, temps_restant

    score = 0
    temps_restant = 30

    score_label.config(
        text="🏆 Score : 0"
    )

    resultat_label.config(
        text=""
    )

    btn_valider.config(state="normal")
    reponse_entry.config(state="normal")

    chrono()
    nouvelle_question()

# ----------------------------
# Fenêtre
# ----------------------------

fenetre = tk.Tk()
fenetre.title("Quiz Multiplications")
fenetre.geometry("800x600")
fenetre.config(bg="#1e1e2f")

# ----------------------------
# Connexion
# ----------------------------

connexion_frame = tk.Frame(
    fenetre,
    bg="#1e1e2f"
)

connexion_frame.pack(expand=True)

titre = tk.Label(
    connexion_frame,
    text="🧮 QUIZ MULTIPLICATION",
    font=("Arial", 24, "bold"),
    fg="gold",
    bg="#1e1e2f"
)
titre.pack(pady=20)

prenom_entry = tk.Entry(
    connexion_frame,
    font=("Arial", 16)
)
prenom_entry.pack(pady=10)

tk.Label(
    connexion_frame,
    text="Choisis ton niveau",
    bg="#1e1e2f",
    fg="white",
    font=("Arial", 12)
).pack()

niveau_var = tk.StringVar()
niveau_var.set("Moyen")

menu = tk.OptionMenu(
    connexion_frame,
    niveau_var,
    "Facile",
    "Moyen",
    "Difficile"
)
menu.pack(pady=10)

btn_start = tk.Button(
    connexion_frame,
    text="🚀 Commencer",
    bg="#4CAF50",
    fg="white",
    font=("Arial", 14),
    command=commencer
)
btn_start.pack(pady=20)

# ----------------------------
# Quiz
# ----------------------------

quiz_frame = tk.Frame(
    fenetre,
    bg="#1e1e2f"
)

bienvenue_label = tk.Label(
    quiz_frame,
    font=("Arial", 18, "bold"),
    bg="#1e1e2f",
    fg="white"
)
bienvenue_label.pack(pady=10)

timer_label = tk.Label(
    quiz_frame,
    text="⏱ Temps : 30",
    font=("Arial", 18, "bold"),
    fg="cyan",
    bg="#1e1e2f"
)
timer_label.pack()

record_label = tk.Label(
    quiz_frame,
    text=f"🥇 Record : {charger_record()}",
    font=("Arial", 16),
    fg="gold",
    bg="#1e1e2f"
)
record_label.pack(pady=5)

question_label = tk.Label(
    quiz_frame,
    text="",
    font=("Arial", 35, "bold"),
    fg="#FFD700",
    bg="#1e1e2f"
)
question_label.pack(pady=30)

reponse_entry = tk.Entry(
    quiz_frame,
    font=("Arial", 20),
    justify="center"
)
reponse_entry.pack()

btn_valider = tk.Button(
    quiz_frame,
    text="✅ Valider",
    font=("Arial", 14),
    bg="#2196F3",
    fg="white",
    command=verifier
)
btn_valider.pack(pady=20)

resultat_label = tk.Label(
    quiz_frame,
    text="",
    font=("Arial", 16, "bold"),
    bg="#1e1e2f"
)
resultat_label.pack()

score_label = tk.Label(
    quiz_frame,
    text="🏆 Score : 0",
    font=("Arial", 20, "bold"),
    fg="white",
    bg="#1e1e2f"
)
score_label.pack(pady=20)

# Boutons

frame_btn = tk.Frame(
    quiz_frame,
    bg="#1e1e2f"
)
frame_btn.pack()

btn_rejouer = tk.Button(
    frame_btn,
    text="🔄 Rejouer",
    font=("Arial", 12),
    bg="orange",
    command=rejouer
)
btn_rejouer.grid(row=0, column=0, padx=10)

btn_quitter = tk.Button(
    frame_btn,
    text="❌ Quitter",
    font=("Arial", 12),
    bg="red",
    fg="white",
    command=fenetre.destroy
)
btn_quitter.grid(row=0, column=1, padx=10)

# Entrée = touche Entrée
fenetre.bind(
    "<Return>",
    lambda event: verifier()
)

fenetre.mainloop()
