import json
import requests

def get_battle_data(player_tag):
    with open("config.json", "r") as f:
        config = json.load(f)
    API_KEY = config["API_KEY"]
    headers = {
        "Authorization": f"Bearer {API_KEY}"
    }
    # Remove any # if user included it
    player_tag = player_tag.lstrip("#").strip()
    encoded_tag = "%23" + player_tag
    api_url = f"https://api.clashroyale.com/v1/players/{encoded_tag}/battlelog"
    response = requests.get(api_url, headers=headers)

    if response.status_code == 200:
        data = response.json()
        with open("response.json", "w") as f:
            json.dump(data, f, indent=4)
        return data
    else:
        print(f"Error fetching data: {response.status_code}")
        return None
def analyze_battle_data(data):
    if not data:
        return {"error": "No battle data available"}

    num_of_battles = len(data)

    wins = 0
    counted_games = 0
    total_change = 0
    card_count = {}
    total_cards = 0
    
    for battle in data:
        trophy_change = battle["team"][0].get("trophyChange", 0)
        
        if trophy_change != 0:
            total_change += trophy_change
            counted_games += 1
            if trophy_change > 0:
                wins += 1
        
        # Count card usage
        cards = battle["team"][0].get("cards", [])
        for card in cards:
            card_name = card.get("name", "Unknown").strip().title()
            card_count[card_name] = card_count.get(card_name, 0) + 1
            total_cards += 1
    
    win_rate = (wins / counted_games * 100) if counted_games > 0 else 0
    avg_trophy_change = (total_change / counted_games) if counted_games > 0 else 0
    
    # Calculate card percentages
    card_percentages = {}
    if total_cards > 0:
        card_percentages = {
            name: (count / total_cards) * 100 
            for name, count in card_count.items()
        }
    
    return {
        "win_rate": round(win_rate, 2),
        "avg_trophy_change": round(avg_trophy_change, 2),
        "total_battles": counted_games,
        "card_percentages": card_percentages,
        "message": f"Analyzed {counted_games} battles"
    }
    print(f"Average trophy change per counted game: {avg_trophy_change:.2f}")

    if avg_trophy_change >=10:
        print("You are on a great winning streak! Keep it up! You are Climbing the Ladder Fast!")
    elif avg_trophy_change >=3 and avg_trophy_change <10:
        print("You have healthy progress in climbing the ladder. Keep going!")
    elif avg_trophy_change > 0 and avg_trophy_change <3:
        print("You are making slow progress. Consider improving your strategies to climb faster.You are stuck or on a plateau.")
    else:
        print("You are losing trophies. Analyze your gameplay and make necessary adjustments to improve your performance.")

if __name__ == "__main__":
    get_battle_data()
    analyze_battle_data()   