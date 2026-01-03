from pokemontcgsdk import Card, Set, Type, Supertype, Subtype, Rarity
from pokemontcgsdk import RestClient
from typing import List, Dict, Optional
import os


class PokemonTCGAPI:
    def __init__(self):
        # Set API key if available
        api_key = os.getenv("POKEMON_TCG_API_KEY", "")
        if api_key:
            RestClient.configure(api_key)

    def search_cards(self, query: str, page: int = 1, page_size: int = 20) -> Dict:
        """
        Search for cards by name
        Returns: {data: [cards], page: int, totalCount: int, pageSize: int}
        """
        try:
            print(f"Searching for cards with name: {query}")

            # Search cards using the SDK
            cards = Card.where(
                q=f'name:{query}*',
                page=page,
                pageSize=page_size,
                orderBy='-set.releaseDate'
            )
            print(cards)
            # Convert Card objects to dictionaries
            card_list = []
            for card in cards:
                card_dict = {
                    'id': card.id,
                    'name': card.name,
                    'supertype': card.supertype,
                    'subtypes': card.subtypes if hasattr(card, 'subtypes') else [],
                    'hp': card.hp if hasattr(card, 'hp') else None,
                    'types': card.types if hasattr(card, 'types') else [],
                    'number': card.number,
                    'artist': card.artist if hasattr(card, 'artist') else None,
                    'rarity': card.rarity if hasattr(card, 'rarity') else None,
                    'set': {
                        'id': card.set.id,
                        'name': card.set.name,
                        'series': card.set.series,
                        'printedTotal': card.set.printedTotal,
                        'total': card.set.total,
                        'releaseDate': card.set.releaseDate,
                        'images': {
                            'symbol': card.set.images.symbol,
                            'logo': card.set.images.logo
                        }
                    },
                    'images': {
                        'small': card.images.small,
                        'large': card.images.large
                    }
                }
                card_list.append(card_dict)

            print(f"Found {len(card_list)} cards")

            return {
                'data': card_list,
                'page': page,
                'pageSize': page_size,
                'totalCount': len(card_list)
            }

        except Exception as e:
            #print(f"Error searching cards: {type(e).__name__}: {e}")
            print(e)
            return {
                'data': [],
                'page': page,
                'pageSize': page_size,
                'totalCount': 0
            }

    def get_card_by_id(self, card_id: str) -> Optional[Dict]:
        """
        Get specific card by ID
        """
        try:
            print(f"Fetching card with ID: {card_id}")
            card = Card.find(card_id)

            if not card:
                return None

            card_dict = {
                'id': card.id,
                'name': card.name,
                'supertype': card.supertype,
                'subtypes': card.subtypes if hasattr(card, 'subtypes') else [],
                'hp': card.hp if hasattr(card, 'hp') else None,
                'types': card.types if hasattr(card, 'types') else [],
                'evolvesFrom': card.evolvesFrom if hasattr(card, 'evolvesFrom') else None,
                'abilities': card.abilities if hasattr(card, 'abilities') else [],
                'attacks': card.attacks if hasattr(card, 'attacks') else [],
                'weaknesses': card.weaknesses if hasattr(card, 'weaknesses') else [],
                'resistances': card.resistances if hasattr(card, 'resistances') else [],
                'retreatCost': card.retreatCost if hasattr(card, 'retreatCost') else [],
                'convertedRetreatCost': card.convertedRetreatCost if hasattr(card, 'convertedRetreatCost') else None,
                'number': card.number,
                'artist': card.artist if hasattr(card, 'artist') else None,
                'rarity': card.rarity if hasattr(card, 'rarity') else None,
                'flavorText': card.flavorText if hasattr(card, 'flavorText') else None,
                'nationalPokedexNumbers': card.nationalPokedexNumbers if hasattr(card,
                                                                                 'nationalPokedexNumbers') else [],
                'legalities': card.legalities if hasattr(card, 'legalities') else {},
                'set': {
                    'id': card.set.id,
                    'name': card.set.name,
                    'series': card.set.series,
                    'printedTotal': card.set.printedTotal,
                    'total': card.set.total,
                    'releaseDate': card.set.releaseDate,
                    'images': {
                        'symbol': card.set.images.symbol,
                        'logo': card.set.images.logo
                    }
                },
                'images': {
                    'small': card.images.small,
                    'large': card.images.large
                }
            }

            return card_dict

        except Exception as e:
            print(f"Error fetching card: {type(e).__name__}: {e}")
            return None

    def search_cards_advanced(self, filters: Dict) -> Dict:
        """
        Advanced search with multiple filters
        """
        try:
            query_parts = []

            # Build query string from filters
            if 'name' in filters and filters['name']:
                query_parts.append(f"name:{filters['name']}*")
            if 'types' in filters and filters['types']:
                query_parts.append(f"types:{filters['types']}")
            if 'supertype' in filters and filters['supertype']:
                query_parts.append(f"supertype:{filters['supertype']}")
            if 'subtypes' in filters and filters['subtypes']:
                query_parts.append(f"subtypes:{filters['subtypes']}")
            if 'set' in filters and filters['set']:
                query_parts.append(f"set.name:{filters['set']}")

            query = ' '.join(query_parts) if query_parts else None

            page = filters.get('page', 1)
            page_size = filters.get('pageSize', 20)

            print(f"Advanced search with query: {query}")

            cards = Card.where(
                q=query,
                page=page,
                pageSize=page_size
            )

            card_list = []
            for card in cards:
                card_dict = {
                    'id': card.id,
                    'name': card.name,
                    'supertype': card.supertype,
                    'subtypes': card.subtypes if hasattr(card, 'subtypes') else [],
                    'hp': card.hp if hasattr(card, 'hp') else None,
                    'types': card.types if hasattr(card, 'types') else [],
                    'number': card.number,
                    'artist': card.artist if hasattr(card, 'artist') else None,
                    'rarity': card.rarity if hasattr(card, 'rarity') else None,
                    'set': {
                        'id': card.set.id,
                        'name': card.set.name,
                        'series': card.set.series,
                        'printedTotal': card.set.printedTotal,
                        'total': card.set.total,
                        'releaseDate': card.set.releaseDate,
                    },
                    'images': {
                        'small': card.images.small,
                        'large': card.images.large
                    }
                }
                card_list.append(card_dict)

            return {
                'data': card_list,
                'page': page,
                'pageSize': page_size,
                'totalCount': len(card_list)
            }

        except Exception as e:
            print(f"Error in advanced search: {type(e).__name__}: {e}")
            return {
                'data': [],
                'page': filters.get('page', 1),
                'pageSize': filters.get('pageSize', 20),
                'totalCount': 0
            }