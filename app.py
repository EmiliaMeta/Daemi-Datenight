"""
app.py

GUI för Daemi Date Night Championship.
Byggt med tkinter (ingår i Python - inget att installera).

Kör:  python app.py
"""
import os
import random
import tkinter as tk
from tkinter import font as tkfont

from presets import *

from tournament_logic import (
    Tournament,
    make_restaurant,
    restaurant_label,
)


def themed_scrollbar(parent, orient, command=None):
    """Scrollbar som smälter in i det mörka temat istället för OS-standardvitt."""
    return tk.Scrollbar(
        parent, orient=orient, command=command,
        bg=BG_PANEL, troughcolor=BG_DARK, activebackground=PANEL_HOVER,
        highlightthickness=0, bd=0, relief="flat", width=10,
        elementborderwidth=0,
    )


# ============================================================
# BRACKET-RITNING PÅ CANVAS (skalar dynamiskt efter tillgänglig yta)
# ============================================================

MARGIN_X = 24
MARGIN_Y = 46


def _compute_layout(rounds, avail_width, avail_height):
    num_rounds = len(rounds)
    num_first = len(rounds[0])

    column_width = max(150, (avail_width - MARGIN_X * 2) / num_rounds)
    box_w = max(110, column_width - 46)

    if num_first > 1:
        first_gap = max(30, (avail_height - MARGIN_Y * 2 - 40) / (num_first - 1))
    else:
        first_gap = max(60, avail_height / 2)

    box_h = max(24, min(56, first_gap * 0.7))
    font_size = max(8, min(13, int(box_h * 0.34)))

    return column_width, box_w, first_gap, box_h, font_size


def draw_bracket(canvas, rounds, round_names, champion=None):
    canvas.delete("all")

    if not rounds or len(rounds[0]) < 2:
        canvas.config(scrollregion=(0, 0, 400, 200))
        return

    canvas.update_idletasks()
    avail_width = max(canvas.winfo_width(), 400)
    avail_height = max(canvas.winfo_height(), 300)

    column_width, box_w, first_gap, box_h, font_size = _compute_layout(
        rounds, avail_width, avail_height
    )
    card_font = ("Helvetica", font_size, "bold")
    header_font = ("Helvetica", max(9, font_size - 2), "bold")

    first_positions = [i * first_gap for i in range(len(rounds[0]))]
    positions = [first_positions]

    for r in range(1, len(rounds)):
        previous = positions[-1]
        current = []
        for i in range(0, len(previous), 2):
            top = previous[i]
            bottom = previous[i + 1]
            current.append((top + bottom) // 2)
        positions.append(current)

    content_height = first_positions[-1] + box_h + MARGIN_Y * 2
    content_width = MARGIN_X * 2 + len(rounds) * column_width

    canvas_width = max(avail_width, content_width)
    canvas_height = max(avail_height, content_height)
    canvas.config(scrollregion=(0, 0, canvas_width, canvas_height))

    # Rundnamn högst upp
    for ridx, name in enumerate(round_names):
        x = MARGIN_X + ridx * column_width + box_w / 2
        canvas.create_text(
            x, 20, text=name, font=header_font, fill=GOLD
        )

    # Linjer mellan rundorna
    for ridx in range(len(rounds) - 1):
        cur_positions = positions[ridx]
        next_positions = positions[ridx + 1]

        x_right = MARGIN_X + ridx * column_width + box_w
        x_left_next = MARGIN_X + (ridx + 1) * column_width
        x_mid = (x_right + x_left_next) / 2

        for m in range(len(next_positions)):
            top_y = MARGIN_Y + cur_positions[m * 2] + box_h / 2
            bottom_y = MARGIN_Y + cur_positions[m * 2 + 1] + box_h / 2
            mid_y = MARGIN_Y + next_positions[m] + box_h / 2

            line_color = "#3f7d76"
            canvas.create_line(x_right, top_y, x_mid, top_y, fill=line_color, width=2)
            canvas.create_line(x_right, bottom_y, x_mid, bottom_y, fill=line_color, width=2)
            canvas.create_line(x_mid, top_y, x_mid, bottom_y, fill=line_color, width=2)
            canvas.create_line(x_mid, mid_y, x_left_next, mid_y, fill=line_color, width=2)

    # Rutor med namn
    for ridx, participants in enumerate(rounds):
        for pidx, participant in enumerate(participants):
            x = MARGIN_X + ridx * column_width
            y = MARGIN_Y + positions[ridx][pidx]

            is_champion_box = (
                champion is not None
                and participant is champion
                and ridx == len(rounds) - 1
            )

            if participant is None:
                fill = BG_CARD_EMPTY
                text_color = TEXT_MUTED
                label = "???"
            else:
                owner = participant["owner"]
                fill = OWNER_CARD_COLOR.get(owner, BG_CARD_HEART)
                text_color = TEXT_LIGHT
                label = restaurant_label(participant)

            if is_champion_box:
                fill = GOLD
                text_color = DARK_TEXT_ON_ACCENT

            canvas.create_rectangle(
                x, y, x + box_w, y + box_h,
                fill=fill, outline=fill,
            )
            canvas.create_text(
                x + box_w / 2, y + box_h / 2,
                text=label, fill=text_color, font=card_font,
                width=box_w - 14,
            )


# ============================================================
# ÅTERANVÄNDBAR "MATCH-VÄLJARE"-WIDGET
# ============================================================

class MatchPicker(tk.Frame):
    """Visar två restauranger som stora klickbara kort + en slump-knapp."""

    def __init__(self, parent, on_choose):
        super().__init__(parent, bg=BG_DARK)
        self.on_choose = on_choose
        self.left = None
        self.right = None

        self.left_btn = tk.Button(
            self, text="", font=FONT_HEADER, wraplength=260,
            bg=BG_CARD_HEART, fg=TEXT_LIGHT, activebackground=ACCENT_PINK,
            relief="flat", padx=20, pady=14, cursor="hand2",
            command=lambda: self._choose("left"),
        )
        self.vs_label = tk.Label(
            self, text="VS", font=("Georgia", 18, "bold"),
            bg=BG_DARK, fg=GOLD,
        )
        self.right_btn = tk.Button(
            self, text="", font=FONT_HEADER, wraplength=260,
            bg=BG_CARD_BLUE, fg=TEXT_LIGHT, activebackground=ACCENT_BLUE,
            relief="flat", padx=20, pady=14, cursor="hand2",
            command=lambda: self._choose("right"),
        )
        self.random_btn = tk.Button(
            self, text="🎲  Slumpa vinnare", font=FONT_SMALL,
            bg=BG_PANEL, fg=GOLD, activebackground=PANEL_HOVER,
            relief="flat", padx=12, pady=6, cursor="hand2",
            command=lambda: self._choose("random"),
        )

        self.left_btn.grid(row=0, column=0, padx=14, pady=6, sticky="nsew")
        self.vs_label.grid(row=0, column=1, padx=8)
        self.right_btn.grid(row=0, column=2, padx=14, pady=6, sticky="nsew")
        self.random_btn.grid(row=1, column=0, columnspan=3, pady=(4, 0))

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(2, weight=1)

    def set_match(self, left, right):
        self.left = left
        self.right = right
        self.left_btn.config(
            text=restaurant_label(left),
            bg=OWNER_CARD_COLOR.get(left["owner"], BG_CARD_HEART),
            activebackground=OWNER_ACCENT_COLOR.get(left["owner"], ACCENT_PINK),
        )
        self.right_btn.config(
            text=restaurant_label(right),
            bg=OWNER_CARD_COLOR.get(right["owner"], BG_CARD_BLUE),
            activebackground=OWNER_ACCENT_COLOR.get(right["owner"], ACCENT_BLUE),
        )

    def _choose(self, which):
        if which == "left":
            winner = self.left
        elif which == "right":
            winner = self.right
        else:
            winner = random.choice([self.left, self.right])
        self.on_choose(winner)


# ============================================================
# INPUT-LISTA (lägg till en restaurang i taget, ta bort med dubbelklick)
# ============================================================

class RestaurantInputList(tk.Frame):
    def __init__(self, parent, accent_color, presets):
        super().__init__(parent, bg=BG_DARK)
        self.accent_color = accent_color
        self.preset_vars = {}

        entry_row = tk.Frame(self, bg=BG_DARK)
        entry_row.pack(fill="x")

        self.entry = tk.Entry(
            entry_row, font=FONT_BODY, bg=BG_PANEL, fg=TEXT_LIGHT,
            insertbackground=TEXT_LIGHT, relief="flat",
        )
        self.entry.pack(side="left", fill="x", expand=True, ipady=7, padx=(0, 8))
        self.entry.bind("<Return>", lambda e: self._add())

        tk.Button(
            entry_row, text="+ Lägg till", font=FONT_BODY,
            bg=accent_color, fg="#ffffff", activebackground=accent_color,
            relief="flat", padx=12, pady=6, cursor="hand2",
            command=self._add,
        ).pack(side="left")

        # ---- Snabbval: klickbara kryssrutor från den förvalda listan ----
        tk.Label(
            self, text=" ",
            font=FONT_SMALL, bg=BG_DARK, fg=TEXT_MUTED, anchor="w",
        ).pack(fill="x", pady=(12, 4))

        preset_frame = tk.Frame(self, bg=BG_DARK)
        preset_frame.pack(fill="x")

        columns = 2
        for index, name in enumerate(presets):
            var = tk.BooleanVar(value=False)
            checkbutton = tk.Checkbutton(
                preset_frame, text=name, variable=var,
                onvalue=True, offvalue=False,
                font=FONT_SMALL, bg=BG_DARK, fg=TEXT_LIGHT,
                selectcolor=BG_PANEL, activebackground=BG_DARK,
                activeforeground=accent_color, anchor="w",
                relief="flat", highlightthickness=0, cursor="hand2",
                command=lambda n=name, v=var: self._toggle_preset(n, v),
            )
            row, col = divmod(index, columns)
            checkbutton.grid(row=row, column=col, sticky="w", padx=(0, 12), pady=1)
            self.preset_vars[name] = var

        preset_frame.grid_columnconfigure(0, weight=1)
        preset_frame.grid_columnconfigure(1, weight=1)

        # ---- Vald lista ----
        tk.Label(
            self, text="Val:", font=FONT_SMALL,
            bg=BG_DARK, fg=TEXT_MUTED, anchor="w",
        ).pack(fill="x", pady=(14, 4))

        list_frame = tk.Frame(self, bg=BG_DARK)
        list_frame.pack(fill="both", expand=True, pady=(0, 2))

        scrollbar = themed_scrollbar(list_frame, "vertical")
        scrollbar.pack(side="right", fill="y")

        self.listbox = tk.Listbox(
            list_frame, font=FONT_BODY, bg=BG_PANEL, fg=TEXT_LIGHT,
            selectbackground=accent_color, selectforeground="#ffffff",
            relief="flat", height=6, activestyle="none",
            yscrollcommand=scrollbar.set, highlightthickness=0,
        )
        self.listbox.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=self.listbox.yview)

        self.listbox.bind("<Double-Button-1>", lambda e: self._remove_selected())
        self.listbox.bind("<Delete>", lambda e: self._remove_selected())
        self.listbox.bind("<BackSpace>", lambda e: self._remove_selected())

        tk.Label(
            self, text="↵ Enter lägger till   •   dubbelklick tar bort",
            font=FONT_SMALL, bg=BG_DARK, fg=TEXT_MUTED,
        ).pack(anchor="w", pady=(4, 0))

    def _add(self):
        text = self.entry.get().strip()
        if text and text not in self.listbox.get(0, "end"):
            self.listbox.insert("end", text)
            self.entry.delete(0, "end")
            if text in self.preset_vars:
                self.preset_vars[text].set(True)
        elif text:
            self.entry.delete(0, "end")
        self.entry.focus_set()

    def _toggle_preset(self, name, var):
        current_items = list(self.listbox.get(0, "end"))

        if var.get():
            if name not in current_items:
                self.listbox.insert("end", name)
        else:
            for index, item in enumerate(current_items):
                if item == name:
                    self.listbox.delete(index)
                    break

    def _remove_selected(self):
        selection = self.listbox.curselection()
        for index in reversed(selection):
            name = self.listbox.get(index)
            self.listbox.delete(index)
            if name in self.preset_vars:
                self.preset_vars[name].set(False)

    def get_items(self):
        return list(self.listbox.get(0, "end"))

    def clear(self):
        self.listbox.delete(0, "end")
        self.entry.delete(0, "end")
        for var in self.preset_vars.values():
            var.set(False)


# ============================================================
# SKÄRMAR
# ============================================================

class ModeScreen(tk.Frame):
    """Landningssida: välj turneringsläge (restaurang/serie/spel/...) och antal spelare."""

    def __init__(self, parent, controller):
        super().__init__(parent, bg=BG_DARK)
        self.controller = controller
        self.selected_mode_id = MODES[0]["id"]
        self.selected_players = 2

        tk.Label(
            self, text="💘  DAEMI DATE NIGHT CHAMPIONSHIP  💘",
            font=FONT_TITLE, bg=BG_DARK, fg=GOLD,
        ).pack(pady=(50, 4))

        tk.Label(
            self, text="Esc = avsluta helskärm   •   F11 = växla helskärm",
            font=FONT_SMALL, bg=BG_DARK, fg=TEXT_MUTED,
        ).pack(pady=(0, 30))

        tk.Label(
            self, text="Vad ska ni turnera om ikväll?",
            font=FONT_HEADER, bg=BG_DARK, fg=TEXT_LIGHT,
        ).pack(pady=(0, 16))

        modes_frame = tk.Frame(self, bg=BG_DARK)
        modes_frame.pack()

        self.mode_buttons = {}
        for i, mode in enumerate(MODES):
            btn = tk.Button(
                modes_frame, text=f'{mode["emoji"]}\n{mode["label"]}',
                font=FONT_HEADER, bg=BG_PANEL, fg=TEXT_LIGHT,
                activebackground=PANEL_HOVER, relief="flat",
                width=13, height=4, cursor="hand2",
                command=lambda m=mode["id"]: self._select_mode(m),
            )
            btn.grid(row=0, column=i, padx=10)
            self.mode_buttons[mode["id"]] = btn

        tk.Label(
            self, text="Hur många spelare?",
            font=FONT_HEADER, bg=BG_DARK, fg=TEXT_LIGHT,
        ).pack(pady=(38, 14))

        players_frame = tk.Frame(self, bg=BG_DARK)
        players_frame.pack()

        self.player_buttons = {}
        for n in (2, 3, 4):
            palette = PLAYER_PALETTE[n - 1]
            btn = tk.Button(
                players_frame, text=str(n), font=FONT_HEADER,
                bg=BG_PANEL, fg=TEXT_LIGHT, activebackground=PANEL_HOVER,
                relief="flat", width=4, height=2, cursor="hand2",
                command=lambda n=n: self._select_players(n),
            )
            btn.grid(row=0, column=n, padx=8)
            self.player_buttons[n] = btn

        tk.Button(
            self, text="Nästa →", font=FONT_HEADER, bg=GOLD, fg=DARK_TEXT_ON_ACCENT,
            activebackground=GOLD_HOVER, relief="flat",
            padx=26, pady=12, cursor="hand2",
            command=self._go_next,
        ).pack(pady=44)

        self._refresh_selection_styles()

    def _select_mode(self, mode_id):
        self.selected_mode_id = mode_id
        self._refresh_selection_styles()

    def _select_players(self, n):
        self.selected_players = n
        self._refresh_selection_styles()

    def _refresh_selection_styles(self):
        for mode_id, btn in self.mode_buttons.items():
            selected = mode_id == self.selected_mode_id
            btn.config(bg=GOLD if selected else BG_PANEL, fg=DARK_TEXT_ON_ACCENT if selected else TEXT_LIGHT)

        for n, btn in self.player_buttons.items():
            selected = n == self.selected_players
            btn.config(bg=GOLD if selected else BG_PANEL, fg=DARK_TEXT_ON_ACCENT if selected else TEXT_LIGHT)

    def _go_next(self):
        mode = next(m for m in MODES if m["id"] == self.selected_mode_id)
        self.controller.setup_players_screen(mode, self.selected_players)


class PlayersScreen(tk.Frame):
    """Varje spelare kryssar i eller skriver in sina alternativ, i sin egen hjärtfärg."""

    def __init__(self, parent, controller):
        super().__init__(parent, bg=BG_DARK)
        self.controller = controller
        self.mode = None
        self.num_players = 2
        self.player_lists = []

        self.header_label = tk.Label(
            self, font=FONT_TITLE, bg=BG_DARK, fg=GOLD,
        )
        self.header_label.pack(pady=(20, 2))

        self.sub_label = tk.Label(
            self, font=FONT_BODY, bg=BG_DARK, fg=TEXT_MUTED,
        )
        self.sub_label.pack(pady=(0, 14))

        nav_row = tk.Frame(self, bg=BG_DARK)
        nav_row.pack(fill="x", padx=30)

        tk.Button(
            nav_row, text="← Tillbaka", font=FONT_SMALL,
            bg=BG_PANEL, fg=TEXT_LIGHT, activebackground=PANEL_HOVER,
            relief="flat", padx=10, pady=4, cursor="hand2",
            command=self.controller.back_to_mode_menu,
        ).pack(side="left")

        self.error_label = tk.Label(
            nav_row, text="", font=FONT_SMALL, bg=BG_DARK, fg=ACCENT_PINK,
        )
        self.error_label.pack(side="left", padx=20)

        tk.Button(
            nav_row, text="🎉  Slumpa och starta turneringen",
            font=FONT_HEADER, bg=GOLD, fg=DARK_TEXT_ON_ACCENT,
            activebackground=GOLD_HOVER, relief="flat",
            padx=18, pady=8, cursor="hand2",
            command=self._start,
        ).pack(side="right")

        # ---- Scrollbart område så allt får plats oavsett fönsterstorlek/antal spelare ----
        scroll_container = tk.Frame(self, bg=BG_DARK)
        scroll_container.pack(fill="both", expand=True, padx=30, pady=(14, 10))

        self.canvas = tk.Canvas(scroll_container, bg=BG_DARK, highlightthickness=0)
        vscroll = themed_scrollbar(scroll_container, "vertical", self.canvas.yview)
        self.canvas.configure(yscrollcommand=vscroll.set)

        vscroll.pack(side="right", fill="y")
        self.canvas.pack(side="left", fill="both", expand=True)

        self.form = tk.Frame(self.canvas, bg=BG_DARK)
        self.form_window = self.canvas.create_window((0, 0), window=self.form, anchor="nw")

        def on_form_configure(event):
            self.canvas.configure(scrollregion=self.canvas.bbox("all"))

        def on_canvas_configure(event):
            self.canvas.itemconfig(self.form_window, width=event.width)

        self.form.bind("<Configure>", on_form_configure)
        self.canvas.bind("<Configure>", on_canvas_configure)

        def on_mousewheel(event):
            self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

        self.canvas.bind_all("<MouseWheel>", on_mousewheel)

    def configure_for(self, mode, num_players):
        self.mode = mode
        self.num_players = num_players

        self.header_label.config(text=f'{mode["emoji"]}  {mode["label"].upper()}')
        self.sub_label.config(
            text=f'Kryssa i {mode["item_word"]} från snabbvalet eller lägg till egna.'
        )
        self.error_label.config(text="")

        for widget in self.form.winfo_children():
            widget.destroy()

        self.player_lists = []
        for i in range(num_players):
            palette = PLAYER_PALETTE[i % len(PLAYER_PALETTE)]

            col_frame = tk.Frame(self.form, bg=BG_DARK)
            col_frame.grid(row=0, column=i, sticky="nsew", padx=12)
            self.form.grid_columnconfigure(i, weight=1)

            tk.Label(
                col_frame, text=f'{palette["emoji"]}  Spelare {i + 1}',
                font=FONT_HEADER, bg=BG_DARK, fg=palette["accent"], anchor="w",
            ).pack(fill="x", pady=(0, 6))

            input_list = RestaurantInputList(col_frame, palette["accent"], mode["presets"])
            input_list.pack(fill="both", expand=True)
            self.player_lists.append(input_list)

    def _start(self):
        items = []
        for i, input_list in enumerate(self.player_lists):
            palette = PLAYER_PALETTE[i % len(PLAYER_PALETTE)]
            for name in input_list.get_items():
                items.append(make_restaurant(name, palette["emoji"]))

        if len(items) < 2:
            self.error_label.config(text="⚠️  Lägg till minst två alternativ totalt.")
            return

        self.error_label.config(text="")
        self.controller.start_tournament(items)


class PreliminaryScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=BG_DARK)
        self.controller = controller

        tk.Label(
            self, text="INLEDANDE RUNDA", font=FONT_TITLE,
            bg=BG_DARK, fg=GOLD,
        ).pack(pady=(30, 4))

        self.progress_label = tk.Label(
            self, text="", font=FONT_BODY, bg=BG_DARK, fg=TEXT_MUTED,
        )
        self.progress_label.pack(pady=(0, 20))

        self.picker = MatchPicker(self, self._on_choose)
        self.picker.pack(pady=10)

        self.advancers_label = tk.Label(
            self, text="", font=FONT_SMALL, bg=BG_DARK,
            fg=TEXT_MUTED, justify="left",
        )
        self.advancers_label.pack(pady=(30, 0))

    def refresh(self):
        t = self.controller.tournament
        match = t.get_preliminary_match()
        total = len(t.preliminary_pairs) // 2
        current = t.preliminary_index + 1
        self.progress_label.config(text=f"Match {current} av {total}")
        self.picker.set_match(match[0], match[1])

        if t.preliminary_automatic:
            names = "\n".join(
                f"  • {restaurant_label(r)}" for r in t.preliminary_automatic
            )
            self.advancers_label.config(
                text="Direkt vidare till huvudbracketen:\n" + names
            )
        else:
            self.advancers_label.config(text="")

    def _on_choose(self, winner):
        self.controller.tournament.submit_preliminary_winner(winner)
        self.controller.refresh_view()


class MainScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=BG_DARK)
        self.controller = controller
        self._last_rounds = None
        self._last_names = None

        self.round_label = tk.Label(
            self, text="", font=("Georgia", 20, "bold"), bg=BG_DARK, fg=GOLD,
        )
        self.round_label.pack(pady=(10, 2))

        self.progress_label = tk.Label(
            self, text="", font=FONT_BODY, bg=BG_DARK, fg=TEXT_MUTED,
        )
        self.progress_label.pack(pady=(0, 6))

        self.picker = MatchPicker(self, self._on_choose)
        self.picker.pack(pady=4)

        canvas_frame = tk.Frame(self, bg=BG_DARK)
        canvas_frame.pack(fill="both", expand=True, padx=16, pady=(10, 12))

        self.canvas = tk.Canvas(
            canvas_frame, bg=BG_PANEL, highlightthickness=0,
        )
        self.canvas.pack(side="left", fill="both", expand=True)

        # Ingen synlig scrollbar (den ritas vit av vissa OS och skär sig mot
        # temat) - bracketen skalar för att fylla ytan, men scrollhjulet
        # funkar som fallback om innehållet ändå skulle bli för stort.
        self.canvas.bind("<MouseWheel>", lambda e: self.canvas.yview_scroll(int(-1 * (e.delta / 120)), "units"))
        self.canvas.bind("<Shift-MouseWheel>", lambda e: self.canvas.xview_scroll(int(-1 * (e.delta / 120)), "units"))
        self.canvas.bind("<Button-4>", lambda e: self.canvas.yview_scroll(-1, "units"))
        self.canvas.bind("<Button-5>", lambda e: self.canvas.yview_scroll(1, "units"))

        self.canvas.bind("<Configure>", self._on_resize)

    def refresh(self):
        t = self.controller.tournament
        match = t.get_current_match()

        self.round_label.config(text=t.current_round_name)
        total = len(t.current_round_pairs)
        current = t.current_round_index + 1
        self.progress_label.config(text=f"Match {current} av {total}")

        self.picker.set_match(match[0], match[1])

        self._last_rounds = t.get_full_bracket_rounds()
        self._last_names = t.round_names_for_bracket(self._last_rounds)
        draw_bracket(self.canvas, self._last_rounds, self._last_names)

    def _on_resize(self, event):
        if self._last_rounds is not None:
            draw_bracket(self.canvas, self._last_rounds, self._last_names)

    def _on_choose(self, winner):
        self.controller.tournament.submit_main_winner(winner)
        self.controller.refresh_view()


class ChampionScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=BG_DARK)
        self.controller = controller

        self.confetti_canvas = tk.Canvas(self, bg=BG_DARK, highlightthickness=0, height=54)
        self.confetti_canvas.pack(fill="x")

        top_row = tk.Frame(self, bg=BG_DARK)
        top_row.pack(fill="x", padx=24, pady=(0, 6))
        top_row.grid_columnconfigure(1, weight=1)

        title_block = tk.Frame(top_row, bg=BG_DARK)
        title_block.grid(row=0, column=0, sticky="w")

        header_line = tk.Frame(title_block, bg=BG_DARK)
        header_line.pack(anchor="w")

        tk.Label(
            header_line, text="🏆  VINNAREN ÄR:", font=FONT_HEADER,
            bg=BG_DARK, fg=GOLD,
        ).pack(side="left")

        self.name_label = tk.Label(
            title_block, text="", font=("Georgia", 24, "bold"),
            bg=BG_DARK, fg=TEXT_LIGHT, anchor="w",
        )
        self.name_label.pack(anchor="w")

        tk.Button(
            top_row, text="🔁  Ny turnering", font=FONT_HEADER,
            bg=GOLD, fg=DARK_TEXT_ON_ACCENT, activebackground=GOLD_HOVER,
            relief="flat", padx=18, pady=8, cursor="hand2",
            command=self.controller.reset,
        ).grid(row=0, column=2, sticky="e")

        canvas_frame = tk.Frame(self, bg=BG_DARK)
        canvas_frame.pack(fill="both", expand=True, padx=16, pady=(6, 16))

        self.canvas = tk.Canvas(
            canvas_frame, bg=BG_PANEL, highlightthickness=0,
        )
        self.canvas.pack(side="left", fill="both", expand=True)

        self.canvas.bind("<MouseWheel>", lambda e: self.canvas.yview_scroll(int(-1 * (e.delta / 120)), "units"))
        self.canvas.bind("<Shift-MouseWheel>", lambda e: self.canvas.xview_scroll(int(-1 * (e.delta / 120)), "units"))
        self.canvas.bind("<Button-4>", lambda e: self.canvas.yview_scroll(-1, "units"))
        self.canvas.bind("<Button-5>", lambda e: self.canvas.yview_scroll(1, "units"))

        self.canvas.bind("<Configure>", self._on_resize)

        self._last_rounds = None
        self._last_names = None

    def refresh(self):
        t = self.controller.tournament
        champion = t.champion

        self.name_label.config(text=restaurant_label(champion))

        self._last_rounds = t.get_full_bracket_rounds()
        self._last_names = t.round_names_for_bracket(self._last_rounds)
        draw_bracket(self.canvas, self._last_rounds, self._last_names, champion=champion)

        self._draw_confetti()

    def _on_resize(self, event):
        if self._last_rounds is not None:
            t = self.controller.tournament
            draw_bracket(self.canvas, self._last_rounds, self._last_names, champion=t.champion)

    def _draw_confetti(self):
        self.confetti_canvas.update_idletasks()
        self.confetti_canvas.delete("all")
        colors = [GOLD, ACCENT_BLUE, "#905773", "#dbc6d1", "#ffffff"]
        width = max(self.confetti_canvas.winfo_width(), 800)
        for _ in range(40):
            x = random.randint(0, width)
            y = random.randint(0, 54)
            size = random.randint(3, 7)
            color = random.choice(colors)
            self.confetti_canvas.create_oval(
                x, y, x + size, y + size, fill=color, outline=color
            )


# ============================================================
# HUVUDAPP / CONTROLLER
# ============================================================

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Daemi Date Night Championship")
        self.geometry("1400x900")
        self.configure(bg=BG_DARK)
        self.minsize(900, 650)

        self._set_icon()

        self.is_fullscreen = True
        self.attributes("-fullscreen", True)
        self.bind("<F11>", self.toggle_fullscreen)
        self.bind("<Escape>", self.exit_fullscreen)

        self.tournament = None

        container = tk.Frame(self, bg=BG_DARK)
        container.pack(fill="both", expand=True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        for ScreenClass in (ModeScreen, PlayersScreen, PreliminaryScreen, MainScreen, ChampionScreen):
            frame = ScreenClass(container, self)
            self.frames[ScreenClass] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show(ModeScreen)

    def _set_icon(self):
        here = os.path.dirname(os.path.abspath(__file__))

        ico_path = os.path.join(here, "heart_icon.ico")
        png_path = os.path.join(here, "heart_icon.png")

        # .ico ger rätt ikon i Windows titelrad/aktivitetsfält
        try:
            if os.path.exists(ico_path):
                self.iconbitmap(ico_path)
        except tk.TclError:
            pass

        # .png fungerar som fallback/komplement på Mac och Linux
        try:
            if os.path.exists(png_path):
                self._icon_image = tk.PhotoImage(file=png_path)
                self.iconphoto(True, self._icon_image)
        except tk.TclError:
            pass

    def toggle_fullscreen(self, event=None):
        self.is_fullscreen = not self.is_fullscreen
        self.attributes("-fullscreen", self.is_fullscreen)

    def exit_fullscreen(self, event=None):
        self.is_fullscreen = False
        self.attributes("-fullscreen", False)

    def show(self, ScreenClass):
        self.frames[ScreenClass].tkraise()

    def setup_players_screen(self, mode, num_players):
        self.frames[PlayersScreen].configure_for(mode, num_players)
        self.show(PlayersScreen)

    def back_to_mode_menu(self):
        self.show(ModeScreen)

    def start_tournament(self, restaurants):
        self.tournament = Tournament(restaurants)
        self.refresh_view()

    def refresh_view(self):
        t = self.tournament

        if t is None:
            self.show(ModeScreen)
            return

        if t.phase == "preliminary":
            self.frames[PreliminaryScreen].refresh()
            self.show(PreliminaryScreen)
        elif t.phase == "main":
            self.frames[MainScreen].refresh()
            self.show(MainScreen)
        elif t.phase == "done":
            self.frames[ChampionScreen].refresh()
            self.show(ChampionScreen)

    def reset(self):
        self.tournament = None
        self.show(ModeScreen)

if __name__ == "__main__":
    app = App()
    
    app.bind("<Escape>", lambda event: app.destroy())
    app.focus_force()

    app.mainloop()