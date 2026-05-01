import pygame

pygame.init()

SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 800
FPS = 60

CARD_WIDTH = 80
CARD_HEIGHT = 120
CARD_SPACING = 30
STACK_OFFSET = 30

SUITS = ['spades', 'hearts', 'diamonds', 'clubs']
SUIT_SYMBOLS = {
    'spades': '♠',
    'hearts': '♥',
    'diamonds': '♦',
    'clubs': '♣'
}
SUIT_COLORS = {
    'spades': (0, 0, 0),
    'hearts': (220, 0, 0),
    'diamonds': (220, 0, 0),
    'clubs': (0, 0, 0)
}
RANKS = ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']
RANK_VALUES = {rank: i+1 for i, rank in enumerate(RANKS)}

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 100, 0)
DARK_GREEN = (0, 80, 0)
LIGHT_GREEN = (0, 150, 0)
GRAY = (128, 128, 128)
LIGHT_GRAY = (200, 200, 200)
DARK_GRAY = (64, 64, 64)
RED = (220, 0, 0)
BLUE = (0, 0, 200)
GOLD = (255, 215, 0)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)

DIFFICULTY = {
    'easy': {
        'name': '简单',
        'suits': 1,
        'description': '1种花色'
    },
    'medium': {
        'name': '中等',
        'suits': 2,
        'description': '2种花色'
    },
    'hard': {
        'name': '困难',
        'suits': 4,
        'description': '4种花色'
    }
}

UNDO_LIMIT = 100
