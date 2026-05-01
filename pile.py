import pygame
from config import CARD_WIDTH, CARD_HEIGHT, STACK_OFFSET, WHITE

class Pile:
    def __init__(self, pile_type, x, y):
        self.pile_type = pile_type
        self.x = x
        self.y = y
        self.cards = []
        self.rect = pygame.Rect(x, y, CARD_WIDTH, CARD_HEIGHT)
        
    def add_card(self, card, update_position=True):
        card.parent = None
        if self.cards:
            last_card = self.cards[-1]
            last_card.child = card
            card.parent = last_card
        self.cards.append(card)
        if update_position:
            self.update_card_positions()
            
    def add_cards(self, cards, update_position=True):
        if not cards:
            return
        
        for card in cards:
            card.parent = None
        
        if self.cards:
            last_card = self.cards[-1]
            first_new_card = cards[0]
            last_card.child = first_new_card
            first_new_card.parent = last_card
        
        self.cards.extend(cards)
        
        if update_position:
            self.update_card_positions()
            
    def remove_card(self, card):
        if card not in self.cards:
            return
        
        index = self.cards.index(card)
        
        if index > 0:
            self.cards[index - 1].child = None
        
        if card.child:
            card.child.parent = None
        
        card.parent = None
        
        self.cards.remove(card)
        self.update_card_positions()
        
    def remove_cards(self, cards):
        if not cards:
            return
        
        first_card = cards[0]
        if first_card not in self.cards:
            return
        
        index = self.cards.index(first_card)
        
        if index > 0:
            self.cards[index - 1].child = None
        
        last_card = cards[-1]
        if last_card.child:
            last_card.child.parent = None
        
        first_card.parent = None
        last_card.child = None
        
        for card in cards:
            if card in self.cards:
                self.cards.remove(card)
        
        self.update_card_positions()
            
    def get_top_card(self):
        if self.cards:
            return self.cards[-1]
        return None
    
    def get_bottom_card(self):
        if self.cards:
            return self.cards[0]
        return None
    
    def flip_top_card(self):
        if self.cards and not self.get_top_card().face_up:
            self.get_top_card().face_up = True
            
    def update_card_positions(self):
        if self.pile_type == 'tableau':
            for i, card in enumerate(self.cards):
                offset_y = i * STACK_OFFSET
                card.set_position(self.x, self.y + offset_y)
        else:
            for card in self.cards:
                card.set_position(self.x, self.y)
                
    def get_card_at_index(self, index):
        if 0 <= index < len(self.cards):
            return self.cards[index]
        return None
    
    def get_index_of_card(self, card):
        if card in self.cards:
            return self.cards.index(card)
        return -1
    
    def contains_point(self, pos):
        if not self.cards:
            return self.rect.collidepoint(pos)
        for card in reversed(self.cards):
            if card.contains_point(pos):
                return True
        return False
    
    def get_card_at_point(self, pos):
        for card in reversed(self.cards):
            if card.contains_point(pos) and card.face_up:
                return card
        if not self.cards:
            return None
        if self.cards[-1].contains_point(pos):
            return self.cards[-1]
        return None
    
    def get_all_cards_from(self, card):
        if card not in self.cards:
            return []
        index = self.cards.index(card)
        return self.cards[index:]
    
    def clear(self):
        for card in self.cards:
            card.parent = None
            card.child = None
        self.cards = []
        
    def draw(self, surface, assets):
        if not self.cards:
            if self.pile_type == 'tableau':
                pygame.draw.rect(surface, (0, 50, 0), 
                               (self.x, self.y, CARD_WIDTH, CARD_HEIGHT), 2)
            else:
                surface.blit(assets['empty_slot'], (self.x, self.y))
        else:
            for card in self.cards:
                card.draw(surface, assets)
                
    def draw_drag(self, surface, assets, drag_cards, drag_offset):
        if not drag_cards:
            return
        for i, card in enumerate(drag_cards):
            offset_y = i * STACK_OFFSET
            temp_x = card.x + drag_offset[0]
            temp_y = card.y + drag_offset[1] + offset_y
            card_surface = assets['cards'][f'{card.suit}_{card.rank}']
            surface.blit(card_surface, (temp_x, temp_y))
    
    def __len__(self):
        return len(self.cards)
    
    def __bool__(self):
        return len(self.cards) > 0
