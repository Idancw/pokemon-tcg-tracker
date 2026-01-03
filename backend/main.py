from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from services.pokemon_tcg_api import PokemonTCGAPI

app = FastAPI(title="Pokemon TCG Tracker API")

# CORS middleware for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Pokemon TCG API service
tcg_api = PokemonTCGAPI()


@app.get("/")
def read_root():
    return {"message": "Pokemon TCG Tracker API is running!"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/api/cards/search")
def search_cards(
        q: str = Query(..., description="Search query (card name)"),
        page: int = Query(1, ge=1),
        pageSize: int = Query(20, ge=1, le=250)
):
    """
    Search for Pokemon cards by name
    Example: /api/cards/search?q=snivy
    """
    results = tcg_api.search_cards(q, page, pageSize)
    return results


@app.get("/api/cards/{card_id}")
def get_card(card_id: str):
    """
    Get specific card by ID
    Example: /api/cards/swsh1-1
    """
    card = tcg_api.get_card_by_id(card_id)
    if card:
        return card
    return {"error": "Card not found"}
