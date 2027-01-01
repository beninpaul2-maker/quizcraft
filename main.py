from models import QuizSession
from storage import get_player_stats, load_decks, record_result


def ask_player_name():
    while True:
        name = input("Enter player name: ").strip()
        if name:
            return name
        print("Player name cannot be empty.")


def choose_deck(decks):
    deck_names = list(decks.keys())
    print("\nAvailable Decks:")
    for idx, name in enumerate(deck_names, start=1):
        count = len(decks[name].questions)
        print(f"  {idx}. {name} ({count} questions)")

    while True:
        choice = input(f"Select a deck (1-{len(deck_names)}): ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(deck_names):
            return deck_names[int(choice) - 1]
        print("Invalid selection. Try again.")


def show_stats(player_name):
    stats = get_player_stats(player_name)
    print("\n" + "=" * 45)
    print(f"  STATS FOR {player_name.upper()}")
    print("=" * 45)
    if not stats:
        print("No completed quizzes yet.")
    else:
        for deck, data in stats.items():
            print(
                f"  {deck}: {data['attempts']} attempt(s) | "
                f"Best: {data['best_score']}/{data['best_total']} ({data['best_pct']:.1f}%)"
            )
    print("=" * 45)


def main():
    decks = load_decks()
    if not decks:
        print("No decks found in decks.json.")
        return

    print("Welcome to QuizCraft (Week 2)!")
    player = ask_player_name()
    current_deck = next(iter(decks))

    while True:
        print(f"\nPlayer: {player} | Active Deck: {current_deck}")
        print("1. Choose deck")
        print("2. Play quiz")
        print("3. View my stats")
        print("4. Switch player")
        print("5. Quit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            current_deck = choose_deck(decks)
            print(f"Active deck set to: {current_deck}")
        elif choice == "2":
            session = QuizSession(decks[current_deck])
            result = session.run()
            record_result(player, result)
            print("Progress saved to progress.json.")
        elif choice == "3":
            show_stats(player)
        elif choice == "4":
            player = ask_player_name()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
