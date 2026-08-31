# Daemi Date Night Championship 💘

Ett turneringsprogram för när man inte kan bestämma sig.

Vad ska vi äta? Vilken film ska vi se? Vad ska vi spela? Vad ska vi göra ikväll?

Istället för att försöka komma överens direkt lägger man in alternativen i en turnering och låter dem mötas två och två tills en vinnare återstår.

## Modes

Appen har fem olika turneringslägen:

- 🍽️ **Restauranger** – bestäm var ni ska äta
- 📺 **TV-serier** – välj vilken serie ni ska börja eller fortsätta med
- 🎬 **Filmer** – avgör kvällens film
- 🎮 **Spel** – välj vad ni ska spela
- 🌐 **Omni Mode** – turnera vad som helst: aktiviteter, utflykter eller andra idéer

Varje läge har en lista med snabbval, men det går också att lägga till helt egna alternativ.

## Hur det fungerar

1. Välj ett turneringsläge.
2. Välj 2–4 spelare.
3. Varje spelare lägger till sina alternativ.
4. Alternativen slumpas in i turneringen.
5. Två alternativ möts i taget.
6. Välj vilket alternativ som går vidare.
7. Fortsätt tills en vinnare återstår.

Kan ni inte ens bestämma vinnaren av en match finns det en **Slumpa vinnare**-knapp.

## Turneringen

Appen bygger automatiskt ett utslagsträd baserat på hur många alternativ som har lagts till.

Om antalet inte passar direkt i ett vanligt turneringsträd körs först en preliminär runda. Därefter fortsätter turneringen genom exempelvis kvartsfinal, semifinal och final.

Bracketen uppdateras under tiden så att man kan följa hela turneringen fram till vinnaren.

## Köra programmet

Projektet är skrivet i Python och gränssnittet är byggt med Tkinter.

Inga externa Python-paket behövs.

Klona repot:

```bash
git clone https://github.com/EmiliaMeta/Daemi-Datenight.git
cd Daemi-Datenight
```

Starta appen:

```bash
python app.py
```

eller på vissa system:

```bash
python3 app.py
```

## Funktioner

- 5 olika turneringslägen
- 2–4 spelare
- Egna alternativ och färdiga snabbval
- Slumpad turneringsordning
- Visuellt turneringsträd
- Automatiska preliminära rundor
- Slumpa vinnaren av en match
- Varje spelare har sin egen färg
- Fullscreen-läge
- Inga externa dependencies

## Kontroller

| Kontroll | Funktion |
|---|---|
| `Enter` | Lägg till ett alternativ |
| Dubbelklick | Ta bort ett alternativ |
| `Delete` / `Backspace` | Ta bort markerat alternativ |
| `F11` | Växla fullscreen |
| `Esc` | Avsluta |

## Projektstruktur

```text
Daemi-Datenight/
├── app.py
├── tournament_logic.py
├── presets.py
├── heart_icon.ico
├── heart_icon.png
└── README.md
```

### `app.py`

Programmets GUI.

Här finns de olika skärmarna, spelarinput, matchväljaren och visualiseringen av turneringsträdet.

### `tournament_logic.py`

Själva turneringsmotorn.

Den hanterar bland annat lottning, preliminära rundor, matcher, vinnare och turneringshistorik.

Logiken är separerad från GUI:t så att turneringen kan köras oberoende av hur den visas.

### `presets.py`

Innehåller appens modes, snabbval, spelarprofiler, färger och styling.

Det är också här nya modes kan läggas till eller de befintliga snabbvalen ändras.

## Lägga till ett eget mode

Nya turneringslägen läggs till i `MODES` i `presets.py`.

Ett mode ser ungefär ut så här:

```python
{
    "id": "example",
    "label": "Example",
    "emoji": "✨",
    "item_word": "alternativ",
    "presets": [
        "Alternativ 1",
        "Alternativ 2",
        "Alternativ 3",
    ],
}
```

Starta om appen efter ändringen så dyker det nya läget upp i huvudmenyn.

## Varför?

För att *"vad ska vi göra ikväll?"* tydligen behöver ett slutspel.