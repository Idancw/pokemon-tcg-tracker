from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean, JSON, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base


class Game(Base):
    __tablename__ = "games"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # Player's deck
    player_deck_id = Column(Integer, ForeignKey("decks.id"), nullable=False)

    # Opponent's deck (can be from deck library or custom)
    opponent_deck_id = Column(Integer, ForeignKey("decks.id"), nullable=True)
    opponent_deck_name = Column(String, nullable=False)
    opponent_name = Column(String, nullable=True)

    # Game result
    player_won = Column(Boolean, nullable=False)

    # Game date
    game_date = Column(DateTime, default=datetime.utcnow)

    # Optional notes
    notes = Column(Text, nullable=True)

    # Turn-by-turn log (advanced feature)
    game_log = Column(JSON, nullable=True, default=list)

    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="games")
    player_deck = relationship("Deck", foreign_keys=[player_deck_id], back_populates="games_as_player")
    opponent_deck = relationship("Deck", foreign_keys=[opponent_deck_id], back_populates="games_as_opponent")
