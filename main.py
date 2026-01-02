from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from cardusage import card_percentages  # import the variable
from analysis import get_battle_data , analyze_battle_data
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow your frontend to fetch
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/card-usage")
def get_card_usage():
    if not card_percentages:
        return {"error": "No data available"}
    return card_percentages
@app.get("/player-data/{player_tag}")
def player_data(player_tag: str):
    data = get_battle_data(player_tag)
    if not data:
        return {"error": "Failed to fetch player data from Clash Royale API"}
    
    analysis = analyze_battle_data(data)
    return analysis