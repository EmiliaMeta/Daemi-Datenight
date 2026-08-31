import random
import math


# ============================================================
# DATE NIGHT BRACKET
# ============================================================

TITLE = " DAEMI DATE NIGHT CHAMPIONSHIP "


# ============================================================
# INPUT
# ============================================================

def get_restaurants():
    """Låt båda personerna skriva in sina restaurangförslag."""

    print("\n" + "=" * 60)
    print(TITLE.center(60))
    print("=" * 60)

    print("\nSkriv restauranger separerade med komma.\n")

    yours = input("❤️  Emilias restauranger: ").strip()
    theirs = input("💙 Daemis restauranger: ").strip()

    yours = [
        r.strip()
        for r in yours.split(",")
        if r.strip()
    ]

    theirs = [
        r.strip()
        for r in theirs.split(",")
        if r.strip()
    ]

    restaurants = []

    for name in yours:
        restaurants.append({
            "name": name,
            "owner": "❤️"
        })

    for name in theirs:
        restaurants.append({
            "name": name,
            "owner": "💙"
        })

    return restaurants


# ============================================================
# RESTAURANT HELPERS
# ============================================================

def restaurant_name(restaurant):

    if restaurant is None:
        return ""

    return restaurant["name"]


def restaurant_label(restaurant):

    if restaurant is None:
        return ""

    return (
        f'{restaurant["name"]} '
        f'{restaurant["owner"]}'
    )


# ============================================================
# MATH / BRACKET HELPERS
# ============================================================

def is_power_of_two(number):

    return (
        number > 0
        and (number & (number - 1)) == 0
    )


def lower_power_of_two(number):
    """
    Närmaste tvåpotens som är <= number.

    Exempel:
    10 -> 8
    13 -> 8
    16 -> 16
    """

    return 2 ** int(
        math.floor(
            math.log2(number)
        )
    )


def prepare_bracket(restaurants):
    """
    Slumpar restaurangerna.

    Vi lägger INTE till några BYEs.
    """

    restaurants = restaurants.copy()

    random.shuffle(restaurants)

    return restaurants


# ============================================================
# ROUND NAMES
# ============================================================

def get_round_name(number_of_participants):

    if number_of_participants == 2:
        return "🏆 FINAL"

    if number_of_participants == 4:
        return "SEMIFINAL"

    if number_of_participants == 8:
        return "KVARTSFINAL"

    if number_of_participants == 16:
        return "ÅTTONDELSFINAL"

    if number_of_participants == 32:
        return "ROUND OF 32"

    return f"INLEDANDE RUNDA ({number_of_participants})"


# ============================================================
# SIMPLE MATCH DISPLAY
# ============================================================

def print_match(left, right, match_number=None):

    left_name = restaurant_label(left)
    right_name = restaurant_label(right)

    width = max(
        len(left_name),
        len(right_name),
        20
    )

    if match_number is not None:
        print(f"\nMATCH {match_number}")

    print()

    print(
        f"{left_name:<{width}} ─────┐"
    )

    print(
        " " * (width + 6)
        + "├── ?"
    )

    print(
        f"{right_name:<{width}} ─────┘"
    )

    print()


# ============================================================
# CHOOSE WINNER
# ============================================================

def choose_winner(left, right):
    """
    Låt Emilia och Daemi välja vinnaren.

    1 = första restaurangen
    2 = andra restaurangen
    3 = slumpa vinnaren
    """

    print("\nVilken restaurang vinner?\n")

    print(
        f"[1] {restaurant_label(left)}"
    )

    print()

    print("            VS")

    print()

    print(
        f"[2] {restaurant_label(right)}"
    )

    print()

    print(
        "[3] 🎲 RANDOM"
    )

    while True:

        choice = input(
            "\nVälj 1, 2 eller 3: "
        ).strip()

        if choice == "1":

            return left

        if choice == "2":

            return right

        if choice == "3":

            print("\n🎲 Slumpar...")

            winner = random.choice(
                [left, right]
            )

            print(
                f"🎲 RANDOM valde "
                f"{restaurant_label(winner)}!"
            )

            return winner

        print(
            "⚠️  Skriv 1, 2 eller 3."
        )


# ============================================================
# COMPLETED ROUND DISPLAY
# ============================================================

def print_completed_round(matches, round_name):

    print("\n")
    print("=" * 70)

    print(
        f"{round_name} — RESULTAT".center(70)
    )

    print("=" * 70)

    for i, match in enumerate(
        matches,
        start=1
    ):

        left = match["left"]
        right = match["right"]
        winner = match["winner"]

        left_name = restaurant_label(left)
        right_name = restaurant_label(right)
        winner_name = restaurant_label(winner)

        width = max(
            len(left_name),
            len(right_name),
            20
        )

        print(f"\nMatch {i}")

        print(
            f"{left_name:<{width}} ─────┐"
        )

        print(
            " " * (width + 6)
            + f"├── {winner_name} ✓"
        )

        print(
            f"{right_name:<{width}} ─────┘"
        )


# ============================================================
# PLAY NORMAL ROUND
# ============================================================

def play_normal_round(participants, round_name):
    """
    Vanlig runda när antalet är:

    2, 4, 8, 16, 32...
    """

    print("\n")
    print("=" * 70)
    print(round_name.center(70))
    print("=" * 70)

    winners = []
    matches = []

    match_number = 1

    for i in range(
        0,
        len(participants),
        2
    ):

        left = participants[i]
        right = participants[i + 1]

        print_match(
            left,
            right,
            match_number
        )

        print(
            "\n" + "-" * 70
        )

        print(
            f"MATCH {match_number}"
        )

        print(
            "-" * 70
        )

        winner = choose_winner(
            left,
            right
        )

        winners.append(winner)

        matches.append({
            "left": left,
            "right": right,
            "winner": winner
        })

        print()

        print(
            f"🏆 {restaurant_label(winner)} "
            f"går vidare!"
        )

        match_number += 1

    print_completed_round(
        matches,
        round_name
    )

    return winners, matches


# ============================================================
# PLAY PRELIMINARY ROUND
# ============================================================

def play_preliminary_round(participants):
    """
    Om vi exempelvis har 10 restauranger:

    närmaste lägre tvåpotens = 8.

    Vi behöver alltså eliminera 2 restauranger.

    Därför spelas 2 matcher:

    4 restauranger spelar.
    6 restauranger går direkt vidare.

    Resultat:

    2 vinnare + 6 direkt vidare = 8.

    Inga BYEs behöver visas.
    """

    number_of_participants = len(
        participants
    )

    target_size = lower_power_of_two(
        number_of_participants
    )

    number_of_matches = (
        number_of_participants
        - target_size
    )

    number_playing = (
        number_of_matches * 2
    )

    playing = participants[
        :number_playing
    ]

    automatic_advancers = participants[
        number_playing:
    ]

    print("\n")
    print("=" * 70)

    print(
        "INLEDANDE RUNDA".center(70)
    )

    print("=" * 70)

    print(
        f"\n{number_of_participants} restauranger "
        f"ska bli {target_size}."
    )

    print(
        f"Därför spelas "
        f"{number_of_matches} "
        f"inledande matcher."
    )

    print()

    # --------------------------------------------------------
    # VISA MATCHER
    # --------------------------------------------------------

    for i in range(
        0,
        len(playing),
        2
    ):

        print_match(
            playing[i],
            playing[i + 1],
            i // 2 + 1
        )

    # --------------------------------------------------------
    # VISA DIREKTKVALIFICERADE
    # --------------------------------------------------------

    if automatic_advancers:

        print(
            "\nDirekt vidare till "
            "huvudbracketen:\n"
        )

        for restaurant in automatic_advancers:

            print(
                f"   • "
                f"{restaurant_label(restaurant)}"
            )

    input(
        "\nTryck ENTER för att spela "
        "den inledande rundan..."
    )

    # --------------------------------------------------------
    # SPELA MATCHER
    # --------------------------------------------------------

    winners = []

    matches = []

    for i in range(
        0,
        len(playing),
        2
    ):

        left = playing[i]
        right = playing[i + 1]

        match_number = (
            i // 2 + 1
        )

        print(
            "\n" + "-" * 70
        )

        print(
            f"MATCH {match_number}"
        )

        print(
            "-" * 70
        )

        print_match(
            left,
            right
        )

        winner = choose_winner(
            left,
            right
        )

        winners.append(winner)

        matches.append({
            "left": left,
            "right": right,
            "winner": winner
        })

        print()

        print(
            f"🏆 {restaurant_label(winner)} "
            f"går vidare!"
        )

    # --------------------------------------------------------
    # BLANDA VINNARE + DIREKTKVALIFICERADE
    # --------------------------------------------------------

    qualified = (
        winners
        + automatic_advancers
    )

    #
    # Slumpa huvudbracketen.
    #
    # Det gör att vinnarna från preliminären
    # inte alltid hamnar på samma ställe.
    #

    random.shuffle(qualified)

    print_completed_round(
        matches,
        "INLEDANDE RUNDA"
    )

    print(
        "\n\nHUVUDBRACKETEN ÄR REDO!"
    )

    print(
        f"\n{len(qualified)} restauranger kvar:\n"
    )

    for restaurant in qualified:

        print(
            f"   • "
            f"{restaurant_label(restaurant)}"
        )

    return (
        qualified,
        matches,
        automatic_advancers
    )


# ============================================================
# FULL BRACKET DISPLAY
# ============================================================

def print_full_bracket(
    initial_participants,
    history
):
    """
    Visar huvudbracketen som ett klassiskt
    single-elimination-träd.

    initial_participants ska alltid vara 2, 4, 8,
    16 osv.

    history innehåller de rundor som redan spelats.
    """

    if len(initial_participants) < 2:
        return

    # ========================================================
    # BYGG RUNDOR
    # ========================================================

    rounds = [
        initial_participants.copy()
    ]

    total_rounds = int(
        math.log2(
            len(initial_participants)
        )
    )

    for round_index in range(
        total_rounds
    ):

        previous = rounds[-1]

        if round_index < len(history):

            matches = history[
                round_index
            ]["matches"]

            next_round = [
                match["winner"]
                for match in matches
            ]

        else:

            next_round = [
                None
                for _ in range(
                    len(previous) // 2
                )
            ]

        rounds.append(
            next_round
        )

    # ========================================================
    # LAYOUT
    # ========================================================

    COLUMN_WIDTH = 34
    FIRST_SPACING = 4

    number_first_round = len(
        initial_participants
    )

    positions = []

    first_positions = [
        i * FIRST_SPACING
        for i in range(
            number_first_round
        )
    ]

    positions.append(
        first_positions
    )

    for round_index in range(
        1,
        len(rounds)
    ):

        previous_positions = positions[-1]

        current_positions = []

        for i in range(
            0,
            len(previous_positions),
            2
        ):

            top = previous_positions[i]
            bottom = previous_positions[i + 1]

            middle = (
                top + bottom
            ) // 2

            current_positions.append(
                middle
            )

        positions.append(
            current_positions
        )

    height = (
        first_positions[-1]
        + 1
    )

    width = (
        len(rounds)
        * COLUMN_WIDTH
    )

    canvas = [
        [" "] * width
        for _ in range(height)
    ]

    # ========================================================
    # CANVAS HELPER
    # ========================================================

    def put(row, column, text):

        if not 0 <= row < height:
            return

        for index, character in enumerate(
            text
        ):

            position = (
                column + index
            )

            if 0 <= position < width:

                canvas[row][position] = (
                    character
                )

    # ========================================================
    # RITA LINJER
    # ========================================================

    for round_index in range(
        len(rounds) - 1
    ):

        current_column = (
            round_index
            * COLUMN_WIDTH
        )

        next_column = (
            (round_index + 1)
            * COLUMN_WIDTH
        )

        line_start = (
            current_column + 20
        )

        vertical_x = (
            next_column - 5
        )

        current_positions = positions[
            round_index
        ]

        next_positions = positions[
            round_index + 1
        ]

        for match_index in range(
            len(next_positions)
        ):

            top = current_positions[
                match_index * 2
            ]

            bottom = current_positions[
                match_index * 2 + 1
            ]

            middle = next_positions[
                match_index
            ]

            # Övre linje

            put(
                top,
                line_start,
                "─" * (
                    vertical_x
                    - line_start
                )
            )

            put(
                top,
                vertical_x,
                "┐"
            )

            # Nedre linje

            put(
                bottom,
                line_start,
                "─" * (
                    vertical_x
                    - line_start
                )
            )

            put(
                bottom,
                vertical_x,
                "┘"
            )

            # Vertikal linje

            for row in range(
                top + 1,
                bottom
            ):

                put(
                    row,
                    vertical_x,
                    "│"
                )

            # Mitten

            put(
                middle,
                vertical_x,
                "├"
            )

            put(
                middle,
                vertical_x + 1,
                "───"
            )

    # ========================================================
    # RITA NAMN
    # ========================================================

    for round_index, participants in enumerate(
        rounds
    ):

        column = (
            round_index
            * COLUMN_WIDTH
        )

        for participant_index, participant in enumerate(
            participants
        ):

            row = positions[
                round_index
            ][participant_index]

            if participant is None:

                text = "???"

            else:

                text = restaurant_label(
                    participant
                )

            put(
                row,
                column,
                text
            )

    # ========================================================
    # RUBRIKER
    # ========================================================

    bracket_width = (
        len(rounds)
        * COLUMN_WIDTH
    )

    print("\n\n")

    print(
        "=" * bracket_width
    )

    print(
        TITLE.center(
            bracket_width
        )
    )

    print(
        "=" * bracket_width
    )

    print()

    headers = []

    for round_participants in rounds:

        amount = len(
            round_participants
        )

        if amount == 1:

            name = "VINNARE"

        else:

            name = get_round_name(
                amount
            )

        headers.append(
            name.center(
                COLUMN_WIDTH
            )
        )

    print(
        "".join(headers)
    )

    print()

    # ========================================================
    # PRINT CANVAS
    # ========================================================

    for row in canvas:

        print(
            "".join(row).rstrip()
        )

    print()

    print(
        "=" * bracket_width
    )

    print()


# ============================================================
# SHOW PRELIMINARY BRACKET
# ============================================================

def print_preliminary_summary(
    participants,
    matches,
    automatic_advancers
):
    """
    Visar en enkel sammanfattning av preliminären.

    Vi försöker inte pressa in preliminären i huvudträdet,
    eftersom huvudträdet börjar när vi nått 2/4/8/16.
    """

    print("\n")
    print("=" * 70)

    print(
        "INLEDANDE RUNDA — KLAR".center(70)
    )

    print("=" * 70)

    for match_number, match in enumerate(
        matches,
        start=1
    ):

        print(
            f"\nMatch {match_number}:"
        )

        print(
            f"   {restaurant_label(match['left'])}"
        )

        print(
            "          VS"
        )

        print(
            f"   {restaurant_label(match['right'])}"
        )

        print(
            f"\n   → "
            f"{restaurant_label(match['winner'])} ✓"
        )

    if automatic_advancers:

        print(
            "\nDirektkvalificerade:"
        )

        for restaurant in automatic_advancers:

            print(
                f"   • "
                f"{restaurant_label(restaurant)}"
            )

    print()


# ============================================================
# TOURNAMENT
# ============================================================

def tournament(restaurants):

    participants = prepare_bracket(
        restaurants
    )

    print(
        "\n\n🎲 Restaurangerna har lottats!"
    )

    print(
        "\nSTARTFÄLT"
    )

    print(
        "-" * 40
    )

    for i, restaurant in enumerate(
        participants,
        start=1
    ):

        print(
            f"{i:>2}. "
            f"{restaurant_label(restaurant)}"
        )

    input(
        "\nTryck ENTER för att starta turneringen..."
    )

    # ========================================================
    # PRELIMINÄR RUNDA VID BEHOV
    # ========================================================

    if not is_power_of_two(
        len(participants)
    ):

        (
            participants,
            preliminary_matches,
            automatic_advancers
        ) = play_preliminary_round(
            participants
        )

        print_preliminary_summary(
            participants,
            preliminary_matches,
            automatic_advancers
        )

        input(
            "\nTryck ENTER för att starta huvudbracketen..."
        )

    # ========================================================
    # HUVUDBRACKET
    # ========================================================

    initial_bracket = (
        participants.copy()
    )

    tournament_history = []

    # Visa bracketen innan första huvudrundan

    print_full_bracket(
        initial_bracket,
        tournament_history
    )

    input(
        "\nTryck ENTER för första matchupen..."
    )

    # ========================================================
    # SPELA TILLS EN VINNARE FINNS
    # ========================================================

    while len(participants) > 1:

        round_name = get_round_name(
            len(participants)
        )

        winners, matches = (
            play_normal_round(
                participants,
                round_name
            )
        )

        tournament_history.append({
            "round_name": round_name,
            "matches": matches
        })

        participants = winners

        # --------------------------------------------
        # VISA HELA TRÄDET EFTER VARJE RUNDA
        # --------------------------------------------

        print_full_bracket(
            initial_bracket,
            tournament_history
        )

        if len(participants) > 1:

            print(
                "\nNästa runda är redo!"
            )

            print(
                "\nKvar i turneringen:"
            )

            for restaurant in participants:

                print(
                    f"   • "
                    f"{restaurant_label(restaurant)}"
                )

            input(
                "\nTryck ENTER för nästa runda..."
            )

    # ========================================================
    # WINNER
    # ========================================================

    winner = participants[0]

    show_champion(
        winner,
        tournament_history
    )


# ============================================================
# CHAMPION
# ============================================================

def show_champion(winner, history):

    name = restaurant_name(
        winner
    )

    owner = winner["owner"]

    print("\n\n")

    print(
        "=" * 60
    )

    print(
        "DAEMI DATE NIGHT WINNER".center(60)
    )

    print()

    print(
        name.upper().center(60)
    )

    print(
        owner.center(60)
    )

    print()

    print(
        "=" * 60
    )

    print(
        "\nVägen till segern:"
    )

    found_match = False

    for round_data in history:

        round_name = round_data[
            "round_name"
        ]

        matches = round_data[
            "matches"
        ]

        for match in matches:

            match_winner = match[
                "winner"
            ]

            if match_winner is winner:

                left = match["left"]
                right = match["right"]

                if left is winner:
                    opponent = right
                else:
                    opponent = left

                print(
                    f"   {round_name}: "
                    f"slog "
                    f"{restaurant_name(opponent)}"
                )

                found_match = True

    if not found_match:

        print(
            "   Vinnaren gick direkt vidare."
        )


# ============================================================
# MAIN
# ============================================================

def main():

    while True:

        restaurants = get_restaurants()

        if len(restaurants) < 2:

            print(
                "\nMinst två restauranger behövs."
            )

            continue

        tournament(
            restaurants
        )

        print(
            "\n" + "=" * 60
        )

        again = input(
            "\nNy turnering? (j/n): "
        ).strip().lower()

        if again not in (
            "j",
            "ja",
            "y",
            "yes"
        ):

            print(
                "\nDate night GO!"
            )

            break


if __name__ == "__main__":
    main()