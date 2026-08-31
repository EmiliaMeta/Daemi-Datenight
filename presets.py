"""
presets.py

Definierar turneringslägena (t.ex. Restauranger, Serier, Spel) och
deras förvalda snabbvalslistor, samt färgpaletten för upp till 4
spelare. Allt här är fritt redigerbart - ändringar laddas nästa gång
appen startar.

Vill du lägga till ett helt nytt läge? Kopiera ett av blocken i MODES
och ändra id/label/emoji/item_word/presets.
"""

MODES = [
    {
        "id": "restaurang",
        "label": "Restauranger",
        "emoji": "🍽️",
        "item_word": "restauranger",
        "presets": [
            "Pizzeria Napoli",
            "Sushi Yama",
            "Thai Garden",
            "Vegan Bowl",
            "Burgerhuset",
            "Steakhouse Prime",
            "Tapas Bar",
            "Ramen Ichi",
            "Trattoria Bella",
            "Krogen på Hörnet",
            "Indiska Palatset",
            "Grekiska Taverna",
            "Falafelbaren",
            "Fiskrestaurangen",
            "Wokrestaurangen",
            "Bistro Central",
        ],
    },
    {
        "id": "serie",
        "label": "TV-serier",
        "emoji": "📺",
        "item_word": "serier",
        "presets": [
            "Breaking Bad",
            "Stranger Things",
            "The Office",
            "Friends",
            "Game of Thrones",
            "The Crown",
            "Succession",
            "The Bear",
            "Severance",
            "True Detective",
            "Fleabag",
            "Chernobyl",
            "The Last of Us",
            "Better Call Saul",
            "Ted Lasso",
            "Dark",
            "Love is Blind",
            "Supernatural",
            "Love Island",
            "WandaVision",
            "Supergirl",
            "3rd planet from the sun",
            "Moesha",
            "All of us",
            "Mickey mouse shorts",
            "Future man",
            "I think you should leave",
            "Degrassi",
            "Hilda furacao",
            "Criminal minds",
            "Gordita chronicles",
            "Why women kill",
            "The neighborhood",
            "White lotus",
            "Hoarders",
            "Clark olofsson",
            "Cruel summer",
            "Shrinking",
            "House of payne",
            "Oz ( med meloni )",
            "Gift vid första ögonkastet",
            "Mononoke anime",
            "Tokusatsu gagaga",
            "Baywatch",
            "Persian love island",
            "Bachelorette",
            "The all devouring whale",
            "The summer hikaru died",
            "Yakuza fiance",
            "Love island usa",
            "Punch punch forever",
            "The summer hikaru died",
            "Takopis original sin",
            "Dr stone",
            "Couples therapy",
            "My husbands not gAy",
            "Somebody somewhere",
            "Lovecraft country",
            "Hell Girl",
            "Forbidden fruits",
            "Burn the Witch",
        ],
    },
    {
        "id": "film",
        "label": "Filmer",
        "emoji": "🎬",
        "item_word": "filmer",
        "presets": [
            "Above the shadows",
            "Big stan",
            "Beastly",
            "Dream girls",
            "Zombieland",
            "Desert flower",
            "Skin",
            "Promising young woman",
            "The nanny diaries",
            "Honey",
            "Carandiru",
            "Minecraft movie",
            "Bottoms",
            "Miss meadows",
            "The fifth element",
            "Resident evil",
            "Hes just not that into you",
            "Watching the detectives",
            "Why did i get married",
            "Why did I get married too",
            "The nutty professor",
            "Dumbo",
            "Date movie",
            "Epic movie",
            "Scary movie",
            "Bladerunner",
            "Epic",
            "The wolf of wallstreet",
            "The ugly stepsister",
            "The disappearanceof haruhi suzumiya (på vintern)",
            "Don jon",
            "Chef (med scarlet johansen)",
            "We need to talk about kevin",
            "Jennifers body",
            "The three musketeers 2011",
            "Yolo 2024 koreansk",
            "Don’t worry darling",
            "Don juan demarco",
            "The road within",
            "The kid who would be king",
            "Chaos walking",
            "Happy death day",
            "Vivarium",
            "What’s eating gilbert grape",
            "Promising young woman",
            "Room for rent",
            "The swan",
            "Tank girl",
            "Ruby sparks",
            "Inu oh",
            "Bombshell (margot robbie)",
            "Two can play that game",
            "Draktränaren (live action)",
            "Bandidas",
            "Sleeping with the enemy",
            "Uptown girls",
            "Lords of chaos",
            "Metal lords",
            "Stepford wives",
            "Waiting to exhale",
            "Lars and the real girl",
            "Apex",
            "The Secret Path",
        ],
    },
    {
        "id": "spel",
        "label": "Spel",
        "emoji": "🎮",
        "item_word": "spel",
        "presets": [
            "Zelda: Breath of the Wild",
            "Zelda: Tears of the Kingdom",
            "Palworld",
            "Slay the Spire 2",
            "Lego Marvel Super Heroes",
            "Portal",
            "Echoes of Aincrad",
            "Final Fantasy XIV",
            "Town of Salem",
            "Minecraft",
            "Overcooked",
            "It Takes Two",
            "Among Us",
            "Just Dance",
            "Jackbox Party Pack",
            "Mario Party",
        ],
    },
    {
        "id": "omni",
        "label": "Omni Mode",
        "emoji": "🌐",
        "item_word": "valfria aktiviteter",
        "presets": [
            "Gå till Ikea",
            "Shoppa",
            "Laga mat",
            "Baka",
            "Kolla solnedgången",
            "Besök museum",
            "Ha picknick",
            "Gå på konsert",
            "Prova sport",
            "Gymma",
            "Läs FNAF",
            "Gå på Yoump",
            "Spelkväll",
            "Gå på bio",
            "Besök marknad",
            "Danskurs",
            "Bowla",
            "Promenad",
            "Filmkväll",
        ]

    }
]




# Upp till 4 spelare, var och en med sitt eget hjärtfärgstema.
# "card_bg" används för brackens rutor, "accent" för knappar/kryssrutor.
# Färgerna matchar appens lotus-tema (mörkgrön/teal/mullbär/rosa/lavendel).
PLAYER_PALETTE = [
    {"emoji": "\u2764\ufe0f", "label": "Rosa", "card_bg": "#7a4961", "accent": "#e2829e"},   # ❤️
    {"emoji": "\U0001F499", "label": "Teal", "card_bg": "#0a5658", "accent": "#12878a"},   # 💙
    {"emoji": "\U0001F49C", "label": "Lila", "card_bg": "#905773", "accent": "#b06f92"},   # 💜
    {"emoji": "\U0001F49A", "label": "Grön", "card_bg": "#245a4f", "accent": "#379b7a"},   # 💚
]


# ============================================================
# FÄRGER / STIL
# ============================================================

BG_DARK = "#d6bbc8"          # djup skogsgrön - huvudbakgrund
BG_PANEL = "#0f423e"         # mörk teal - paneler, listor, canvas
BG_CARD_HEART = "#7a4961"    # fallback-kortfärg (mullbär/rosa)
BG_CARD_BLUE = "#0a5658"     # fallback-kortfärg (teal)
BG_CARD_EMPTY = "#1f4844"    # neutral platshållarruta ("???")
GOLD = "#e2829e"             # primär accent/highlight - rosa lotusblad
GOLD_HOVER = "#eaa7bb"       # ljusare rosa, hover på GOLD-knappar
TEXT_LIGHT = "#101616"       # varmvit text
TEXT_MUTED = "#a4949c"       # dämpad lavendel/mullbär
ACCENT_PINK = "#e2829e"      # rosa
ACCENT_BLUE = "#12878a"      # teal
DARK_TEXT_ON_ACCENT = "#0f241e"  # nästan svart grön - text ovanpå ljusa/klara ytor
PANEL_HOVER = "#155450"      # hover-färg för mörka panelknappar

FONT_TITLE = ("Georgia", 26, "bold")
FONT_HEADER = ("Helvetica", 16, "bold")
FONT_BODY = ("Helvetica", 12)
FONT_CARD = ("Helvetica", 13, "bold")
FONT_SMALL = ("Helvetica", 10)

# owner-emoji -> kortfärg/accentfärg, byggt från spelarpaletten i restaurant_presets.py
OWNER_CARD_COLOR = {p["emoji"]: p["card_bg"] for p in PLAYER_PALETTE}
OWNER_ACCENT_COLOR = {p["emoji"]: p["accent"] for p in PLAYER_PALETTE}

