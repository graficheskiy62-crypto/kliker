import customtkinter as ctk
from PIL import Image
import os

# ── Настройки и состояние игры ──────────────────────────────────────────
score = 0           # Текущие очки
click_power = 1     # Сила клика
upgrade_cost = 10   # Стоимость улучшения

# Безопасная загрузка картинки
try:
    cimg = ctk.CTkImage(light_image=Image.open("animal.png"), size=(200, 200))
except FileNotFoundError:
    cimg = None
    print("⚠️ Файл 'animal.png' не найден. Кнопка будет отображать эмодзи.")

# ── Логика игры ────────────────────────────────────────────────────────
def on_click():
    """Срабатывает при нажатии на главную кнопку."""
    global score
    score += click_power
    score_label.configure(text=f"🍪 {score}")
    update_shop_ui()

def buy_upgrade():
    """Логика покупки улучшения."""
    global score, click_power, upgrade_cost
    if score >= upgrade_cost:
        score -= upgrade_cost
        click_power += 1
        upgrade_cost = int(upgrade_cost * 1.5)  # Цена растёт на 50%
        score_label.configure(text=f"🍪 {score}")
        update_shop_ui()

def update_shop_ui():
    """Обновляет текст и состояние кнопки магазина."""
    shop_btn.configure(text=f"КУПИТЬ ({upgrade_cost})")
    if score >= upgrade_cost:
        shop_btn.configure(state="normal", fg_color="#6C63FF", hover_color="#5A52E0")
    else:
        shop_btn.configure(state="disabled", fg_color="#B0B0B0", hover_color="#B0B0B0")

# ── Интерфейс (UI) ──────────────────────────────────────────────────────
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Мой Кликер")
app.geometry("400x600")
app.configure(fg_color="#F8F9FA")

# Счёт
score_label = ctk.CTkLabel(
    app, 
    text="🍪 0", 
    font=("Golos Text", 36, "bold")
)
score_label.pack(pady=(40, 10))

# Кнопка-кликер
if cimg:
    click_btn = ctk.CTkButton(
        app, 
        text="", 
        image=cimg, 
        command=on_click, 
        fg_color="transparent", 
        hover_color="#E8E6FF", 
        width=200, 
        height=200, 
        corner_radius=100
    )
else:
    # Запасной вариант, если картинки нет
    click_btn = ctk.CTkButton(
        app, 
        text="🐾", 
        command=on_click, 
        fg_color="transparent", 
        hover_color="#E8E6FF", 
        width=200, 
        height=200, 
        corner_radius=100,
        font=("Segoe UI Emoji", 60)
    )
click_btn.pack(pady=10)

# Магазин
shop_label = ctk.CTkLabel(
    app, 
    text="Магазин улучшений", 
    font=("Golos Text", 20, "bold")
)
shop_label.pack(pady=(20, 5))

shop_btn = ctk.CTkButton(
    app, 
    text=f"КУПИТЬ ({upgrade_cost})", 
    command=buy_upgrade,
    fg_color="#6C63FF", 
    hover_color="#5A52E0", 
    font=("Golos Text", 16), 
    width=180, 
    height=40
)
shop_btn.pack(pady=10)

# Инициализация состояния кнопки магазина при старте
update_shop_ui()

# Запуск
app.mainloop()