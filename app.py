import threading
import subprocess
import sys
from pathlib import Path
import tkinter.messagebox as messagebox
from tkinter import filedialog

import customtkinter as ctk
from docx import Document
from pypdf import PdfReader

from engine import TTSEngine

# ==========================================
# Налаштування
# ==========================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ==========================================
# TTS
# ==========================================

tts = TTSEngine()
last_file = None

# ==========================================
# Вікно
# ==========================================

app = ctk.CTk()
app.title("🤖 OB_AI_TTS")
app.geometry("900x700")
app.minsize(700, 550)

# ==========================================
# Заголовок
# ==========================================

title = ctk.CTkLabel(
    app,
    text="🤖 OB_AI_TTS",
    font=("Segoe UI", 26, "bold")
)

title.pack(pady=(15, 10))

# ==========================================
# Назва файлу
# ==========================================

filename_label = ctk.CTkLabel(
    app,
    text="Назва файлу (необов'язково):",
    anchor="w",
    font=("Segoe UI", 14)
)

filename_label.pack(fill="x", padx=20)

filename_entry = ctk.CTkEntry(
    app,
    height=35,
    font=("Segoe UI", 15),
    placeholder_text="Наприклад: Івана_3_16"
)

filename_entry.pack(fill="x", padx=20, pady=(5, 10))

# ==========================================
# Поле тексту
# ==========================================

textbox = ctk.CTkTextbox(
    app,
    font=("Segoe UI", 16),
    wrap="word"
)

textbox.pack(
    padx=20,
    pady=10,
    fill="both",
    expand=True
)

textbox.focus()

# ==========================================
# Лічильник
# ==========================================

char_label = ctk.CTkLabel(
    app,
    text="Символів: 0",
    font=("Segoe UI", 12)
)

char_label.pack()

# ==========================================
# Статус
# ==========================================

status = ctk.CTkLabel(
    app,
    text="Готовий.",
    font=("Segoe UI", 13)
)

status.pack(pady=(5, 10))

# ==========================================
# Функції
# ==========================================

def update_counter(event=None):

    text = textbox.get("1.0", "end-1c")
    char_label.configure(text=f"Символів: {len(text)}")


def clear():

    textbox.delete("1.0", "end")
    update_counter()
    textbox.focus()


def open_output():

    if getattr(sys, "frozen", False):
        output = Path(sys.executable).parent / "output"
    else:
        output = Path(__file__).resolve().parent / "output"

    output.mkdir(exist_ok=True)

    subprocess.Popen(f'explorer "{output}"')


def play_last():

    global last_file

    if last_file is None:

        messagebox.showinfo(
            "OB_AI_TTS",
            "Спочатку створіть озвучку."
        )

        return

    subprocess.Popen(str(last_file), shell=True)


def open_document():

    filename = filedialog.askopenfilename(

        title="Відкрити документ",

        filetypes=[

            ("Текст", "*.txt"),

            ("Word", "*.docx"),

            ("PDF", "*.pdf"),

            ("Усі файли", "*.*")

        ]

    )

    if not filename:
        return

    text = ""

    try:

        if filename.lower().endswith(".txt"):

            with open(filename, "r", encoding="utf-8") as f:
                text = f.read()

        elif filename.lower().endswith(".docx"):

            doc = Document(filename)

            text = "\n".join(
                p.text for p in doc.paragraphs
            )

        elif filename.lower().endswith(".pdf"):

            pdf = PdfReader(filename)

            pages = []

            for page in pdf.pages:

                page_text = page.extract_text()

                if page_text:
                    pages.append(page_text)

            text = "\n".join(pages)

        textbox.delete("1.0", "end")
        textbox.insert("1.0", text)

        update_counter()

    except Exception as e:

        messagebox.showerror(
            "Помилка",
            str(e)
        )


def worker():

    global last_file

    text = textbox.get("1.0", "end").strip()
    filename = filename_entry.get().strip()

    if not text:

        app.after(
            0,
            lambda: messagebox.showwarning(
                "OB_AI_TTS",
                "Введіть текст."
            )
        )

        app.after(0, lambda: button.configure(state="normal"))
        return

    app.after(
        0,
        lambda: status.configure(text="⏳ Озвучення...")
    )

    try:

        wav = tts.synthesize(
            text,
            filename if filename else None
        )

        last_file = wav

        app.after(
            0,
            lambda: status.configure(
                text=f"✅ Готово\n{wav.name}"
            )
        )

    except Exception as e:

        app.after(
            0,
            lambda: messagebox.showerror(
                "Помилка",
                str(e)
            )
        )

    finally:

        app.after(
            0,
            lambda: button.configure(state="normal")
        )


def start():

    button.configure(state="disabled")

    threading.Thread(
        target=worker,
        daemon=True
    ).start()

# ==========================================
# Кнопки
# ==========================================

buttons = ctk.CTkFrame(app)
buttons.pack(pady=10)

open_button = ctk.CTkButton(
    buttons,
    text="📄 Документ",
    width=160,
    command=open_document
)
open_button.grid(row=0, column=0, padx=5)

button = ctk.CTkButton(
    buttons,
    text="🎤 Озвучити",
    width=160,
    command=start
)
button.grid(row=0, column=1, padx=5)

clear_button = ctk.CTkButton(
    buttons,
    text="🗑 Очистити",
    width=160,
    command=clear
)
clear_button.grid(row=0, column=2, padx=5)

folder_button = ctk.CTkButton(
    buttons,
    text="📂 Output",
    width=160,
    command=open_output
)
folder_button.grid(row=0, column=3, padx=5)

play_button = ctk.CTkButton(
    buttons,
    text="▶ Прослухати",
    width=160,
    command=play_last
)
play_button.grid(row=0, column=4, padx=5)

# ==========================================
# Гарячі клавіші
# ==========================================

textbox.bind("<KeyRelease>", update_counter)

textbox.bind(
    "<Control-Return>",
    lambda e: start()
)

# ==========================================
footer = ctk.CTkLabel(
    app,
    text="OB_AI_TTS • Version 2.0 • Offline AI Ukrainian TTS • © Engineer 2026",
    font=("Segoe UI", 11),
    text_color="gray"
)

footer.pack(pady=(5,10))
app.mainloop()