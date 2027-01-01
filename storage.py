import json
from models import Deck


def load_decks(path="decks.json"):
    """Load decks from a JSON file and return a dict of {name: Deck}."""
    with open(path, "r", encoding="utf-8-sig") as file:
        raw_data = json.load(file)
    return {
        name: Deck.from_list(name, items)
        for name, items in raw_data.items()
    }


def load_progress(path="progress.json"):
    """Load saved progress, starting fresh if progress.json does not exist."""
    try:
        with open(path, "r", encoding="utf-8-sig") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def save_progress(progress, path="progress.json"):
    """Save the full progress dictionary to JSON."""
    with open(path, "w", encoding="utf-8") as file:
        json.dump(progress, file, indent=2)


def record_result(player_name, result, path="progress.json"):
    """Append one quiz result under a player's name and persist to disk."""
    progress = load_progress(path)
    progress.setdefault(player_name, []).append(result)
    save_progress(progress, path)


def get_player_stats(player_name, path="progress.json"):
    """Compute attempts and best score per deck for a player."""
    progress = load_progress(path)
    history = progress.get(player_name, [])
    stats = {}

    for entry in history:
        deck = entry["deck"]
        score = entry["score"]
        total = entry["total"]
        pct = (score / total) * 100 if total > 0 else 0

        if deck not in stats:
            stats[deck] = {
                "attempts": 0,
                "best_score": score,
                "best_total": total,
                "best_pct": pct,
            }

        stats[deck]["attempts"] += 1
        if pct > stats[deck]["best_pct"]:
            stats[deck]["best_score"] = score
            stats[deck]["best_total"] = total
            stats[deck]["best_pct"] = pct

    return stats
