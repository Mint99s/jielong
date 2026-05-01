import pygame
from config import (
    CARD_WIDTH, CARD_HEIGHT, WHITE, BLACK, SUIT_SYMBOLS, SUIT_COLORS,
    GRAY, DARK_GRAY
)

class Card:
    def __init__(self, suit, rank, face_up=False):
        self.suit = suit
        self.rank = rank
        self.face_up = face_up
        self.x = 0
        self.y = 0
        self.parent = None
        self.child = None
        self.rect = pygame.Rect(self.x, self.y, CARD_WIDTH, CARD_HEIGHT)
        
    def get_color(self):
        return SUIT_COLORS[self.suit]
    
    def get_suit_symbol(self):
        return SUIT_SYMBOLS[self.suit]
    
    def get_value(self):
        rank_values = {
            'A': 1, '2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7,
            '8': 8, '9': 9, '10': 10, 'J': 11, 'Q': 12, 'K': 13
        }
        return rank_values[self.rank]
    
    def set_position(self, x, y):
        self.x = x
        self.y = y
        self.rect.topleft = (x, y)
        
    def contains_point(self, pos):
        return self.rect.collidepoint(pos)
    
    def get_chain(self):
        chain = []
        current = self
        while current:
            chain.append(current)
            current = current.child
        return chain
    
    def is_valid_chain(self):
        if not self.face_up:
            return False
        
        draggable = self.get_draggable_chain()
        
        if len(draggable) < 2:
            return True
        
        for i in range(len(draggable) - 1):
            current = draggable[i]
            next_card = draggable[i + 1]
            if not next_card.face_up:
                return False
            if current.get_value() != next_card.get_value() + 1:
                return False
            if current.suit != next_card.suit:
                return False
        return True
    
    def get_draggable_chain(self):
        if not self.face_up:
            return []
        
        chain = [self]
        current = self
        
        while current.child:
            next_card = current.child
            if not next_card.face_up:
                break
            if current.get_value() != next_card.get_value() + 1:
                break
            if current.suit != next_card.suit:
                break
            chain.append(next_card)
            current = next_card
            
        return chain
    
    def can_drag(self):
        if not self.face_up:
            return False
        
        if not self.child or not self.child.face_up:
            return True
        
        draggable = self.get_draggable_chain()
        return len(draggable) > 1
    
    def is_complete_sequence(self):
        if not self.face_up or self.rank != 'K':
            return False
        chain = self.get_chain()
        if len(chain) != 13:
            return False
        expected_rank = 13
        for card in chain:
            if card.get_value() != expected_rank:
                return False
            if card.suit != self.suit:
                return False
            expected_rank -= 1
        return True
    
    def draw(self, surface, assets, highlight=False):
        if self.face_up:
            surface.blit(assets['cards'][f'{self.suit}_{self.rank}'], (self.x, self.y))
        else:
            surface.blit(assets['card_back'], (self.x, self.y))
        
        if highlight:
            pygame.draw.rect(surface, (255, 215, 0), 
                           (self.x, self.y, CARD_WIDTH, CARD_HEIGHT), 3)
    
    def __repr__(self):
        return f'{self.rank} of {self.suit}'
