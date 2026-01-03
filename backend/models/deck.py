from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base


class Deck(Base):
    __tablename__ = "decks"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    name = Column(String, nullable=False)
    description = Column(Text, nullable=True)

    # Store the card ID of the representative card
    representative_card_id = Column(String, nullable=True)

    # Store deck cards as JSON array of card objects
    # Each card: {id, name, count, images, set, etc}
    cards = Column(JSON, nullable=False, default=list)

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    owner = relationship("User", back_populates="decks")
    games_as_player = relationship("Game", foreign_keys="Game.player_deck_id", back_populates="player_deck")
    games_as_opponent = relationship("Game", foreign_keys="Game.opponent_deck_id", back_populates="opponent_deck")