"""
tournament_logic.py

Ren spellogik för Daemi Date Night Championship.
Inga print()/input() här - bara data och tillståndsövergångar,
så att ett GUI (eller vad som helst) kan driva turneringen
match för match.
"""

import random
import math


# ============================================================
# RESTAURANG-HJÄLPARE
# ============================================================

def make_restaurant(name, owner):
    return {"name": name, "owner": owner}


def restaurant_name(restaurant):
    if restaurant is None:
        return ""
    return restaurant["name"]


def restaurant_label(restaurant):
    if restaurant is None:
        return "???"
    return f'{restaurant["name"]} {restaurant["owner"]}'


# ============================================================
# MATTE-HJÄLPARE
# ============================================================

def is_power_of_two(number):
    return number > 0 and (number & (number - 1)) == 0


def lower_power_of_two(number):
    """Närmaste tvåpotens som är <= number. Ex: 10 -> 8, 13 -> 8, 16 -> 16."""
    return 2 ** int(math.floor(math.log2(number)))


def get_round_name(number_of_participants):
    names = {
        2: "FINAL",
        4: "SEMIFINAL",
        8: "KVARTSFINAL",
        16: "ÅTTONDELSFINAL",
        32: "ROUND OF 32",
    }
    return names.get(
        number_of_participants,
        f"INLEDANDE RUNDA ({number_of_participants})",
    )


# ============================================================
# TOURNAMENT - tillståndsmaskin som GUI:t driver
# ============================================================

class Tournament:
    """
    Fas-flöde:

    1. "preliminary" (bara om antalet inte är en tvåpotens)
       - get_preliminary_match() / submit_preliminary_winner(winner)
    2. "main"
       - get_current_match() / submit_main_winner(winner)
    3. "done"
       - champion är satt, path_to_victory() ger vägen dit
    """

    def __init__(self, restaurants):
        self.participants = restaurants.copy()
        random.shuffle(self.participants)

        self.phase = None

        # Preliminär runda
        self.preliminary_pairs = []
        self.preliminary_automatic = []
        self.preliminary_matches = []
        self.preliminary_index = 0

        # Huvudbracket
        self.initial_bracket = None
        self.history = []  # [{round_name, matches:[{left,right,winner}]}]
        self.current_round_pairs = []
        self.current_round_index = 0
        self.current_round_winners = []
        self.current_round_matches = []
        self.current_round_name = ""

        self.champion = None

        self._setup()

    # --------------------------------------------------------
    # SETUP
    # --------------------------------------------------------

    def _setup(self):
        n = len(self.participants)

        if not is_power_of_two(n):
            self.phase = "preliminary"

            target_size = lower_power_of_two(n)
            number_of_matches = n - target_size
            number_playing = number_of_matches * 2

            self.preliminary_pairs = self.participants[:number_playing]
            self.preliminary_automatic = self.participants[number_playing:]
            self.preliminary_index = 0
            self.preliminary_matches = []
        else:
            self._start_main(self.participants)

    def _start_main(self, participants):
        self.phase = "main"
        self.initial_bracket = participants.copy()
        self._start_round(participants, get_round_name(len(participants)))

    def _start_round(self, participants, round_name):
        self.current_round_name = round_name
        self.current_round_pairs = [
            (participants[i], participants[i + 1])
            for i in range(0, len(participants), 2)
        ]
        self.current_round_index = 0
        self.current_round_winners = []
        self.current_round_matches = []

    # --------------------------------------------------------
    # PRELIMINÄR RUNDA
    # --------------------------------------------------------

    def get_preliminary_match(self):
        if self.phase != "preliminary":
            return None
        i = self.preliminary_index * 2
        if i + 1 >= len(self.preliminary_pairs):
            return None
        return (self.preliminary_pairs[i], self.preliminary_pairs[i + 1])

    def submit_preliminary_winner(self, winner):
        i = self.preliminary_index * 2
        left = self.preliminary_pairs[i]
        right = self.preliminary_pairs[i + 1]

        self.preliminary_matches.append(
            {"left": left, "right": right, "winner": winner}
        )
        self.preliminary_index += 1

        if self.preliminary_index * 2 >= len(self.preliminary_pairs):
            winners = [m["winner"] for m in self.preliminary_matches]
            qualified = winners + self.preliminary_automatic
            random.shuffle(qualified)
            self._start_main(qualified)

    # --------------------------------------------------------
    # HUVUDBRACKET
    # --------------------------------------------------------

    def get_current_match(self):
        if self.phase != "main":
            return None
        if self.current_round_index >= len(self.current_round_pairs):
            return None
        return self.current_round_pairs[self.current_round_index]

    def submit_main_winner(self, winner):
        left, right = self.current_round_pairs[self.current_round_index]

        self.current_round_matches.append(
            {"left": left, "right": right, "winner": winner}
        )
        self.current_round_winners.append(winner)
        self.current_round_index += 1

        if self.current_round_index >= len(self.current_round_pairs):
            self.history.append(
                {
                    "round_name": self.current_round_name,
                    "matches": self.current_round_matches,
                }
            )

            if len(self.current_round_winners) == 1:
                self.champion = self.current_round_winners[0]
                self.phase = "done"
            else:
                self._start_round(
                    self.current_round_winners,
                    get_round_name(len(self.current_round_winners)),
                )

    def is_finished(self):
        return self.phase == "done"

    # --------------------------------------------------------
    # FÖR VISUALISERING
    # --------------------------------------------------------

    def get_full_bracket_rounds(self):
        """
        Lista av rundor (lista med restaurang-eller-None) för att
        rita hela trädet, inklusive pågående/okända matcher som None.
        Tom lista om vi fortfarande är i preliminären.
        """
        if self.initial_bracket is None:
            return []

        rounds = [self.initial_bracket.copy()]
        total_rounds = int(math.log2(len(self.initial_bracket)))

        for round_index in range(total_rounds):
            previous = rounds[-1]

            if round_index < len(self.history):
                matches = self.history[round_index]["matches"]
                next_round = [m["winner"] for m in matches]
            else:
                next_round = [None] * (len(previous) // 2)

            rounds.append(next_round)

        return rounds

    def round_names_for_bracket(self, rounds):
        names = []
        for participants in rounds:
            amount = len(participants)
            if amount == 1:
                names.append("VINNARE")
            else:
                names.append(get_round_name(amount))
        return names

    def path_to_victory(self):
        result = []
        for round_data in self.history:
            for match in round_data["matches"]:
               if match["winner"] is self.champion:
                   if match["left"] is self.champion:
                       opponent = match["right"]
                   else:
                       opponent = match["left"]
                   result.append((round_data["round_name"], opponent))
        return result


def parse_restaurant_input(text, owner):
    """'Namn1, Namn2, Namn3' -> [restaurant, ...] med given owner-emoji."""
    names = [part.strip() for part in text.split(",") if part.strip()]
    return [make_restaurant(name, owner) for name in names]
