# 💘 Daemi Date Night Championship

Ett litet turneringsprogram där ni matar in restaurangförslag och röstar
er fram till en vinnare i en visuell bracket – med knappar, färger och
ett ritat turneringsträd.

## Filer

Lägg dessa filer i **samma mapp**:

- `app.py` – programmet du kör (GUI)
- `tournament_logic.py` – spellogiken som `app.py` använder
- `restaurant_presets.py` – er egen redigerbara lista med snabbvalsrestauranger
- `heart_icon.ico` – appens ikon (Windows titelrad/aktivitetsfält)
- `heart_icon.png` – appens ikon (Mac/Linux)
- `generate_icon.py` – valfritt, skapade ikonfilerna ovan. Behövs inte
  för att köra appen, bara om du vill rita om ikonen.

(README.md är bara denna instruktionsfil, den behövs inte för att köra.)

## Så kör du det

Du behöver Python 3 (har du redan om du kan köra `.py`-filer).
`tkinter`, som GUI:t bygger på, ingår i standard-Python på Windows och
Mac. På vissa Linux-distributioner behöver du installera det separat:

```bash
# Bara om du får felet "No module named tkinter" (Linux):
sudo apt install python3-tk
```

Kör sedan i mappen där filerna ligger:

```bash
python3 app.py
```

(på Windows kan det heta `python app.py`)

Ett fönster öppnas – inget mer krångel.

## Hur det funkar

1. **Startskärm** – kryssa i restauranger från **snabbvalslistan** (klicka
   bara i rutan) och/eller skriv egna: skriv namnet, tryck **Enter**
   (eller klicka **+ Lägg till**). Ångrar ni er? Dubbelklicka på
   restaurangen i listan (eller markera + tryck Delete) för att ta bort
   den – kryssrutan bockas då automatiskt ur.
   - Vill ni ändra vilka restauranger som finns i snabbvalslistan? Öppna
     `restaurant_presets.py` i valfri textredigerare och ändra listan
     `PRESET_RESTAURANTS`. Sparas automatiskt till nästa gång ni startar
     appen.
2. **Inledande runda** (visas bara om antalet restauranger inte är en
   jämn tvåpotens, t.ex. 3, 5, 7, 10...) – de extra restaurangerna möts
   parvis tills resten passar in i en snygg bracket (2, 4, 8, 16...).
3. **Huvudbracket** – klicka på den restaurang som vinner varje match,
   eller tryck 🎲 för att slumpa. Hela turneringsträdet ritas upp och
   uppdateras efter varje match, och skalas automatiskt så att det får
   plats i fönstret utan att man behöver scrolla (oavsett om ni är 4
   eller 32 restauranger).
4. **Vinnarskärm** – visar champion högst upp tillsammans med vägen dit,
   och **hela turneringsträdet** med alla rundor och resultat kvar att
   bläddra igenom, plus en knapp för att starta en ny turnering.

## Helskärm

Appen öppnas i **helskärmsläge** direkt. Tangenter:

- **Esc** – avsluta helskärm
- **F11** – växla helskärm av/på

Smaklig måltid! 🍽️
