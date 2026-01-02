from analysis import get_battle_data
from collections import Counter

card_counter = Counter()
data = get_battle_data("LUJY98PRC")
total_battles = len(data)

for battle in data:
    # Assuming your player is always the first in "team"
    player = battle["team"][0]
    for card in player.get("cards", []):
        card_counter[card["name"]] += 1
    for card in player.get("supportCards", []):
        card_counter[card["name"]] += 1

# Calculate percentage usage per battle
card_percentages = {card: (count / total_battles) * 100 for card, count in card_counter.items()}

# Print results
for card, pct in sorted(card_percentages.items(), key=lambda x: -x[1]):
    print(f"{card}: {pct:.2f}%")
