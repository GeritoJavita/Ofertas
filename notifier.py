import customtkinter as ctk

ctk.set_appearance_mode("dark")

app = ctk.CTk()
app.withdraw()

active_popups = []  # lista global


def show_popup(deal):

    price = f"{int(deal['price']):,}".replace(",", ".")
    width = 420
    height = 100
    spacing = 15

    popup = ctk.CTkToplevel(app)
    popup.overrideredirect(True)
    popup.attributes("-topmost", True)
    popup.attributes("-alpha", 0.0)  # empieza invisible

    screen_width = popup.winfo_screenwidth()
    screen_height = popup.winfo_screenheight()

    x = screen_width - width - 20

    # posición en stack
    y = screen_height - ((height + spacing) * (len(active_popups) + 1)) - 40

    popup.geometry(f"{width}x{height}+{x}+{y}")

    main_frame = ctk.CTkFrame(
        popup,
        corner_radius=20,
        fg_color="#0f0f0f"
    )
    main_frame.pack(fill="both", expand=True)

    green_bar = ctk.CTkFrame(
        main_frame,
        width=8,
        fg_color="#107C10",
        corner_radius=20
    )
    green_bar.pack(side="left", fill="y")

    content = ctk.CTkFrame(main_frame, fg_color="transparent")
    content.pack(fill="both", expand=True, padx=15, pady=15)

    icon = ctk.CTkLabel(content, text="🎮", font=("Segoe UI", 24))
    icon.pack(side="left", padx=(0, 15))

    text = (
        f"OFERTA DESBLOQUEADA\n"
        f"{deal['name']}\n"
        f"{deal['discount']}% OFF • ${price} COP"
    )

    label = ctk.CTkLabel(
        content,
        text=text,
        justify="left",
        anchor="w",
        wraplength=280,
        font=("Segoe UI", 12)
    )
    label.pack(side="left", fill="both", expand=True)

    active_popups.append(popup)

    fade_in(popup)
    popup.after(5000, lambda: fade_out(popup))


def fade_in(window, alpha=0.0):
    alpha += 0.05
    window.attributes("-alpha", alpha)
    if alpha < 1.0:
        window.after(20, lambda: fade_in(window, alpha))


def fade_out(window, alpha=1.0):
    alpha -= 0.05
    window.attributes("-alpha", alpha)
    if alpha > 0:
        window.after(20, lambda: fade_out(window, alpha))
    else:
        if window in active_popups:
            active_popups.remove(window)
        window.destroy()
        reposition_popups()


def reposition_popups():
    width = 420
    height = 100
    spacing = 15

    screen_width = app.winfo_screenwidth()
    screen_height = app.winfo_screenheight()
    x = screen_width - width - 20

    for index, popup in enumerate(active_popups):
        y = screen_height - ((height + spacing) * (index + 1)) - 40
        popup.geometry(f"{width}x{height}+{x}+{y}")
