import sys
import os
import json
import ctypes
import subprocess
import winreg
import tkinter as tk
from tkinter import messagebox


# ==========================================
# VANSAND NOTICE MANAGER
# Version 0.0.1
# Developer: Vansand Games
# ==========================================

APP_NAME = "Vansand Notice Manager"
VERSION = "0.0.1"

BG = "#11141B"
PANEL = "#1A1F2A"
FIELD = "#252B38"
ACCENT = "#42D6C4"
ACCENT_DARK = "#168F88"
WHITE = "#FFFFFF"
MUTED = "#8994A5"
WARNING = "#D9A441"

REG_PATH = (
    r"SOFTWARE\Microsoft\Windows\CurrentVersion"
    r"\Policies\System"
)

def resource_path(filename):
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, filename)
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), filename)

# ==========================================
# LANGUAGE SETTINGS
# ==========================================

LANGUAGES = {
    "ru": "Русский 🇷🇺",
    "en": "English 🇬🇧",
    "kk": "Қазақша 🇰🇿",
    "hi": "हिन्दी 🇮🇳"
}

TRANSLATIONS = {
    "ru": {
        "title": "Заголовок сообщения",
        "message": "Текст предупреждения",
        "title_hint": "Введите заголовок...",
        "message_hint": "Введите текст предупреждения...",
        "apply": "Применить",
        "apply_restart": "Применить и перезагрузить",
        "clear": "Очистить",
        "warning": "Для применения изменений необходима перезагрузка Windows.",
        "empty": "Заполните заголовок и текст предупреждения.",
        "success": "Настройки успешно сохранены!",
        "restart_question": "Перезагрузить Windows сейчас?\n\nНесохранённые данные могут быть потеряны.",
        "restart_error": "Не удалось перезагрузить Windows:\n{}",
        "clear_question": "Удалить системное предупреждение?",
        "clear_success": "Системное предупреждение очищено.",
        "clear_empty": "Предупреждение уже отсутствует.",
        "error": "Ошибка:\n{}",
        "admin_error": "Не удалось получить права администратора.",
        "windows": "Утилита Windows",
        "language": "Язык:",
        "language_changed": "Язык интерфейса изменён.",
        "restart_saved": "Настройки сохранены. Для их применения необходима перезагрузка."
    },

    "en": {
        "title": "Message title",
        "message": "Warning message",
        "title_hint": "Enter title...",
        "message_hint": "Enter warning message...",
        "apply": "Apply",
        "apply_restart": "Apply and Restart",
        "clear": "Clear",
        "warning": "Windows must be restarted for changes to take effect.",
        "empty": "Enter both the title and warning message.",
        "success": "Settings successfully saved!",
        "restart_question": "Restart Windows now?\n\nUnsaved data may be lost.",
        "restart_error": "Could not restart Windows:\n{}",
        "clear_question": "Remove the system warning?",
        "clear_success": "System warning cleared.",
        "clear_empty": "No warning is currently configured.",
        "error": "Error:\n{}",
        "admin_error": "Could not obtain administrator privileges.",
        "windows": "Windows Utility",
        "language": "Language:",
        "language_changed": "Interface language changed.",
        "restart_saved": "Settings saved. Windows must be restarted for changes to take effect."
    },

    "kk": {
        "title": "Хабарлама тақырыбы",
        "message": "Ескерту мәтіні",
        "title_hint": "Тақырыпты енгізіңіз...",
        "message_hint": "Ескерту мәтінін енгізіңіз...",
        "apply": "Қолдану",
        "apply_restart": "Қолдану және қайта іске қосу",
        "clear": "Тазалау",
        "warning": "Өзгерістерді қолдану үшін Windows жүйесін қайта іске қосу қажет.",
        "empty": "Тақырып пен ескерту мәтінін енгізіңіз.",
        "success": "Параметрлер сәтті сақталды!",
        "restart_question": "Windows жүйесін қазір қайта іске қосу керек пе?\n\nСақталмаған деректер жоғалуы мүмкін.",
        "restart_error": "Қайта іске қосу мүмкін болмады:\n{}",
        "clear_question": "Жүйелік ескертуді өшіргіңіз келе ме?",
        "clear_success": "Жүйелік ескерту тазартылды.",
        "clear_empty": "Ескерту орнатылмаған.",
        "error": "Қате:\n{}",
        "admin_error": "Әкімші құқықтарын алу мүмкін болмады.",
        "windows": "Windows утилитасы",
        "language": "Тіл:",
        "language_changed": "Интерфейс тілі өзгертілді.",
        "restart_saved": "Параметрлер сақталды. Өзгерістерді қолдану үшін Windows жүйесін қайта іске қосу қажет."
    },

    "hi": {
        "title": "संदेश का शीर्षक",
        "message": "चेतावनी संदेश",
        "title_hint": "शीर्षक दर्ज करें...",
        "message_hint": "चेतावनी संदेश दर्ज करें...",
        "apply": "लागू करें",
        "apply_restart": "लागू करें और रीस्टार्ट करें",
        "clear": "साफ़ करें",
        "warning": "बदलाव लागू करने के लिए Windows को रीस्टार्ट करना आवश्यक है।",
        "empty": "शीर्षक और चेतावनी संदेश दोनों दर्ज करें।",
        "success": "सेटिंग्स सफलतापूर्वक सहेजी गईं!",
        "restart_question": "क्या आप अभी Windows रीस्टार्ट करना चाहते हैं?\n\nअसहेजा डेटा खो सकता है।",
        "restart_error": "Windows रीस्टार्ट नहीं हो सका:\n{}",
        "clear_question": "क्या आप सिस्टम चेतावनी हटाना चाहते हैं?",
        "clear_success": "सिस्टम चेतावनी हटा दी गई।",
        "clear_empty": "कोई चेतावनी सेट नहीं है।",
        "error": "त्रुटि:\n{}",
        "admin_error": "व्यवस्थापक अधिकार प्राप्त नहीं हो सके।",
        "windows": "Windows उपयोगिता",
        "language": "भाषा:",
        "language_changed": "इंटरफ़ेस भाषा बदल दी गई।",
        "restart_saved": "सेटिंग्स सहेजी गईं। बदलाव लागू करने के लिए Windows रीस्टार्ट करें।"
    }
}


# ==========================================
# LANGUAGE DETECTION AND SAVING
# ==========================================

APP_FOLDER = os.path.join(
    os.environ.get("APPDATA", os.path.expanduser("~")),
    "VansandNoticeManager"
)

CONFIG_FILE = os.path.join(APP_FOLDER, "config.json")


def detect_language():
    try:
        lang_id = ctypes.windll.kernel32.GetUserDefaultUILanguage()
        primary = lang_id & 0x3FF

        return {
            0x19: "ru",
            0x09: "en",
            0x3F: "kk",
            0x39: "hi"
        }.get(primary, "en")

    except Exception:
        return "en"


def load_language():
    try:
        with open(CONFIG_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        language = data.get("language", "en")

        if language in LANGUAGES:
            return language

    except (OSError, ValueError, TypeError):
        pass

    return detect_language()


def save_language(language):
    try:
        os.makedirs(APP_FOLDER, exist_ok=True)

        with open(CONFIG_FILE, "w", encoding="utf-8") as file:
            json.dump(
                {"language": language},
                file,
                ensure_ascii=False,
                indent=4
            )

    except OSError as error:
        print("Language save error:", error)


LANGUAGE = load_language()
T = TRANSLATIONS[LANGUAGE]


# ==========================================
# ADMINISTRATOR
# ==========================================

def is_admin():
    try:
        return bool(ctypes.windll.shell32.IsUserAnAdmin())
    except Exception:
        return False


def run_as_admin():
    if is_admin():
        return True

    if getattr(sys, "frozen", False):
        executable = sys.executable
        arguments = subprocess.list2cmdline(sys.argv[1:])
    else:
        executable = sys.executable
        arguments = subprocess.list2cmdline(
            [os.path.abspath(__file__), *sys.argv[1:]]
        )

    result = ctypes.windll.shell32.ShellExecuteW(
        None,
        "runas",
        executable,
        arguments,
        None,
        1
    )

    if result <= 32:
        messagebox.showerror(APP_NAME, T["admin_error"])

    return False


# ==========================================
# PLACEHOLDERS
# ==========================================

def setup_entry_placeholder(widget, placeholder):
    widget.insert(0, placeholder)
    widget.config(fg=MUTED)

    def focus_in(event):
        if widget.get() == placeholder:
            widget.delete(0, "end")
            widget.config(fg=WHITE)

    def focus_out(event):
        if not widget.get().strip():
            widget.delete(0, "end")
            widget.insert(0, placeholder)
            widget.config(fg=MUTED)

    widget.bind("<FocusIn>", focus_in)
    widget.bind("<FocusOut>", focus_out)


def setup_text_placeholder(widget, placeholder):
    widget.insert("1.0", placeholder)
    widget.config(fg=MUTED)

    def focus_in(event):
        if widget.get("1.0", "end-1c") == placeholder:
            widget.delete("1.0", "end")
            widget.config(fg=WHITE)

    def focus_out(event):
        if not widget.get("1.0", "end-1c").strip():
            widget.delete("1.0", "end")
            widget.insert("1.0", placeholder)
            widget.config(fg=MUTED)

    widget.bind("<FocusIn>", focus_in)
    widget.bind("<FocusOut>", focus_out)


# ==========================================
# REGISTRY
# ==========================================

def apply_warning():
    caption = title_entry.get().strip()
    message = message_entry.get("1.0", "end-1c").strip()

    if caption == T["title_hint"]:
        caption = ""

    if message == T["message_hint"]:
        message = ""

    if not caption or not message:
        messagebox.showwarning(APP_NAME, T["empty"])
        return False

    try:
        with winreg.CreateKeyEx(
            winreg.HKEY_LOCAL_MACHINE,
            REG_PATH,
            0,
            winreg.KEY_SET_VALUE
        ) as key:

            winreg.SetValueEx(
                key, "LegalNoticeCaption", 0,
                winreg.REG_SZ, caption
            )

            winreg.SetValueEx(
                key, "LegalNoticeText", 0,
                winreg.REG_SZ, message
            )

        return True

    except Exception as error:
        messagebox.showerror(
            APP_NAME,
            T["error"].format(error)
        )
        return False


# ==========================================
# CLEAR
# ==========================================

def clear_warning():
    if not messagebox.askyesno(APP_NAME, T["clear_question"]):
        return

    try:
        with winreg.CreateKeyEx(
            winreg.HKEY_LOCAL_MACHINE,
            REG_PATH,
            0,
            winreg.KEY_SET_VALUE
        ) as key:

            winreg.SetValueEx(
                key,
                "LegalNoticeCaption",
                0,
                winreg.REG_SZ,
                ""
            )

            winreg.SetValueEx(
                key,
                "LegalNoticeText",
                0,
                winreg.REG_SZ,
                ""
            )

        messagebox.showinfo(APP_NAME, T["clear_success"])

    except Exception as error:
        messagebox.showerror(
            APP_NAME,
            T["error"].format(error)
        )


# ==========================================
# RESTART
# ==========================================

def restart_windows():
    if not messagebox.askyesno(APP_NAME, T["restart_question"]):
        return

    try:
        subprocess.Popen(["shutdown", "/r", "/t", "5"])
    except Exception as error:
        messagebox.showerror(
            APP_NAME,
            T["restart_error"].format(error)
        )


def apply_and_restart():
    if not apply_warning():
        return

    if messagebox.askyesno(APP_NAME, T["restart_question"]):
        try:
            subprocess.Popen(["shutdown", "/r", "/t", "5"])
        except Exception as error:
            messagebox.showerror(
                APP_NAME,
                T["restart_error"].format(error)
            )


# ==========================================
# INTERFACE
# ==========================================

root = tk.Tk()
root.iconbitmap(default=resource_path("icon.ico"))
root.title(APP_NAME)
root.geometry("720x650")
root.resizable(False, False)
root.configure(bg=BG)

# HEADER

header = tk.Frame(root, bg=BG)
header.pack(fill="x", padx=32, pady=(24, 18))

brand_row = tk.Frame(header, bg=BG)
brand_row.pack(fill="x")

brand = tk.Frame(brand_row, bg=BG)
brand.pack(side="left", anchor="w")

brand_title = tk.Frame(brand, bg=BG)
brand_title.pack(anchor="w")

tk.Label(
    brand_title,
    text="VANSAND",
    font=("Segoe UI", 22, "bold"),
    fg=ACCENT,
    bg=BG
).pack(side="left")

tk.Label(
    brand_title,
    text=" Notice Manager",
    font=("Segoe UI", 22, "bold"),
    fg=WHITE,
    bg=BG
).pack(side="left")

# LANGUAGE SELECTOR

language_box = tk.Frame(brand_row, bg=BG)
language_box.pack(side="right", anchor="ne", pady=(2, 0))

language_label = tk.Label(
    language_box,
    text=T["language"],
    font=("Segoe UI", 9, "bold"),
    fg=MUTED,
    bg=BG
)
language_label.pack(anchor="w", pady=(0, 5))

language_var = tk.StringVar(value=LANGUAGES[LANGUAGE])

language_menu = tk.OptionMenu(
    language_box,
    language_var,
    *LANGUAGES.values()
)
language_menu.config(
    bg=FIELD,
    fg=WHITE,
    activebackground=ACCENT,
    activeforeground=BG,
    relief="flat",
    bd=0,
    highlightthickness=0,
    font=("Segoe UI", 9),
    width=15,
    padx=8,
    pady=5,
    cursor="hand2"
)
language_menu["menu"].config(
    bg=FIELD,
    fg=WHITE,
    activebackground=ACCENT,
    activeforeground=BG,
    activeborderwidth=0,
    bd=0,
    font=("Segoe UI", 9)
)
language_menu.pack()

subtitle = tk.Label(
    header,
    font=("Segoe UI", 10),
    fg=MUTED,
    bg=BG
)
subtitle.pack(anchor="w", pady=(8, 0))

# ACCENT DIVIDER

tk.Frame(root, bg=ACCENT_DARK, height=2).pack(
    fill="x", padx=32, pady=(0, 16)
)

# MAIN PANEL

panel = tk.Frame(
    root,
    bg=PANEL,
    highlightthickness=1,
    highlightbackground="#293241"
)
panel.pack(fill="both", expand=True, padx=28, pady=(0, 14))

# TITLE INPUT

title_label = tk.Label(
    panel,
    text=T["title"],
    font=("Segoe UI", 10, "bold"),
    fg=WHITE,
    bg=PANEL
)
title_label.pack(anchor="w", padx=24, pady=(22, 8))

title_entry = tk.Entry(
    panel,
    font=("Segoe UI", 11),
    bg=FIELD,
    fg=WHITE,
    insertbackground=ACCENT,
    relief="flat",
    bd=0,
    highlightthickness=1,
    highlightbackground="#30394A",
    highlightcolor=ACCENT
)
title_entry.pack(fill="x", padx=24, ipady=12)

setup_entry_placeholder(title_entry, T["title_hint"])

# MESSAGE INPUT

message_label = tk.Label(
    panel,
    text=T["message"],
    font=("Segoe UI", 10, "bold"),
    fg=WHITE,
    bg=PANEL
)
message_label.pack(anchor="w", padx=24, pady=(20, 8))

message_entry = tk.Text(
    panel,
    height=7,
    font=("Segoe UI", 10),
    bg=FIELD,
    fg=WHITE,
    insertbackground=ACCENT,
    relief="flat",
    bd=0,
    wrap="word",
    padx=12,
    pady=12,
    highlightthickness=1,
    highlightbackground="#30394A",
    highlightcolor=ACCENT
)
message_entry.pack(fill="x", padx=24)

setup_text_placeholder(message_entry, T["message_hint"])

# WARNING BANNER

warning_frame = tk.Frame(
    panel,
    bg="#382F1D",
    highlightthickness=1,
    highlightbackground="#594827"
)
warning_frame.pack(fill="x", padx=24, pady=(18, 8))

warning_icon = tk.Label(
    warning_frame,
    text="!",
    font=("Segoe UI", 16, "bold"),
    fg=WARNING,
    bg="#382F1D"
)
warning_icon.pack(side="left", padx=(14, 10), pady=10)

warning_label = tk.Label(
    warning_frame,
    text=T["warning"],
    font=("Segoe UI", 9),
    fg="#E9D5A5",
    bg="#382F1D",
    wraplength=530,
    justify="left"
)
warning_label.pack(
    side="left",
    fill="x",
    expand=True,
    padx=(0, 14),
    pady=10
)

# BUTTONS

buttons = tk.Frame(panel, bg=PANEL)
buttons.pack(fill="x", padx=24, pady=(14, 8))


def create_button(parent, text, command, bg, fg, width):
    return tk.Button(
        parent,
        text=text,
        command=command,
        font=("Segoe UI", 9, "bold"),
        bg=bg,
        fg=fg,
        activebackground=ACCENT,
        activeforeground=BG,
        relief="flat",
        bd=0,
        cursor="hand2",
        width=width,
        pady=12,
        padx=8
    )


apply_button = create_button(
    buttons,
    T["apply"],
    lambda: (
        messagebox.showinfo(APP_NAME, T["success"])
        if apply_warning() else None
    ),
    ACCENT_DARK,
    WHITE,
    16
)
apply_button.grid(row=0, column=0, padx=(0, 10), pady=4, sticky="ew")

apply_restart_button = create_button(
    buttons,
    T["apply_restart"],
    apply_and_restart,
    ACCENT,
    BG,
    27
)
apply_restart_button.grid(row=0, column=1, padx=(0, 10), pady=4, sticky="ew")

clear_button = create_button(
    buttons,
    T["clear"],
    clear_warning,
    "#343C4D",
    WHITE,
    13
)
clear_button.grid(row=0, column=2, pady=4, sticky="ew")

buttons.grid_columnconfigure(0, weight=1)
buttons.grid_columnconfigure(1, weight=2)
buttons.grid_columnconfigure(2, weight=1)

# FOOTER

footer = tk.Frame(root, bg=BG)
footer.pack(fill="x", padx=32, pady=(0, 14))

footer_copyright = tk.Label(
    footer,
    text="© 2026 Vansand Games",
    font=("Segoe UI", 9, "bold"),
    fg=MUTED,
    bg=BG
)
footer_copyright.pack(side="left")

footer_right = tk.Frame(footer, bg=BG)
footer_right.pack(side="right")

footer_version = tk.Label(
    footer_right,
    text=f"Version {VERSION}",
    font=("Segoe UI", 9),
    fg=MUTED,
    bg=BG
)
footer_version.pack(side="left", padx=(0, 12))

footer_platform = tk.Label(
    footer_right,
    text=T["windows"],
    font=("Segoe UI", 9, "bold"),
    fg=ACCENT,
    bg=BG
)
footer_platform.pack(side="left")


# ==========================================
# CHANGE LANGUAGE
# ==========================================

def change_language(*args):
    global LANGUAGE, T

    selected = language_var.get()

    new_language = next(
        (code for code, name in LANGUAGES.items()
         if name == selected),
        LANGUAGE
    )

    if new_language == LANGUAGE:
        return

    old = T
    LANGUAGE = new_language
    T = TRANSLATIONS[LANGUAGE]

    save_language(LANGUAGE)

    # Update placeholders only when they are still visible.
    if title_entry.get() == old["title_hint"]:
        title_entry.delete(0, "end")
        title_entry.insert(0, T["title_hint"])
        title_entry.config(fg=MUTED)

    if message_entry.get("1.0", "end-1c") == old["message_hint"]:
        message_entry.delete("1.0", "end")
        message_entry.insert("1.0", T["message_hint"])
        message_entry.config(fg=MUTED)

    subtitle.config(text=T["subtitle"])
    language_label.config(text=T["language"])
    title_label.config(text=T["title"])
    message_label.config(text=T["message"])
    warning_label.config(text=T["warning"])

    apply_button.config(text=T["apply"])
    apply_restart_button.config(text=T["apply_restart"])
    clear_button.config(text=T["clear"])

    footer_platform.config(text=T["windows"])

    root.update_idletasks()


language_var.trace_add("write", change_language)


# ==========================================
# START
# ==========================================

def startup():
    if not run_as_admin():
        root.destroy()


root.after(100, startup)
root.mainloop()

