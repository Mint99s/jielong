import pygame
import random
import time
from card import Card
from pile import Pile
from rules import GameRules
from config import (
    SUITS, RANKS, CARD_WIDTH, CARD_HEIGHT, CARD_SPACING, STACK_OFFSET,
    SCREEN_WIDTH, SCREEN_HEIGHT, DIFFICULTY, UNDO_LIMIT
)

class GameManager:
    def __init__(self, difficulty='medium'):
        self.difficulty = difficulty
        self.suit_count = DIFFICULTY[difficulty]['suits']
        
        self.deck = []
        self.tableau_piles = []
        self.stock_pile = None
        self.foundation_piles = []
        
        self.moves = 0
        self.start_time = None
        self.elapsed_time = 0
        self.game_state = 'playing'
        
        self.undo_stack = []
        self.hint_data = None
        self.hint_timer = 0
        
        self.selected_card = None
        self.selected_pile = None
        self.drag_cards = []
        self.drag_offset = (0, 0)
        self.is_dragging = False
        
        self._init_piles()
        
    def _init_piles(self):
        start_x = 50
        start_y = 150
        spacing = (SCREEN_WIDTH - 100 - 10 * CARD_WIDTH) // 9
        
        for i in range(10):
            x = start_x + i * (CARD_WIDTH + spacing)
            pile = Pile('tableau', x, start_y)
            self.tableau_piles.append(pile)
            
        stock_x = SCREEN_WIDTH - 150
        stock_y = 50
        self.stock_pile = Pile('stock', stock_x, stock_y)
        
        foundation_x = 50
        foundation_y = 50
        for i in range(8):
            x = foundation_x + i * (CARD_WIDTH + 10)
            pile = Pile('foundation', x, foundation_y)
            self.foundation_piles.append(pile)
            
    def create_deck(self):
        self.deck = []
        selected_suits = SUITS[:self.suit_count]
        decks_needed = 104 // (len(selected_suits) * 13)
        
        for _ in range(decks_needed):
            for suit in selected_suits:
                for rank in RANKS:
                    card = Card(suit, rank, face_up=False)
                    self.deck.append(card)
                    
    def shuffle_deck(self):
        random.shuffle(self.deck)
        
    def deal_initial_cards(self):
        for pile in self.tableau_piles:
            pile.clear()
            
        card_index = 0
        for row in range(6):
            for col in range(10):
                if card_index >= len(self.deck):
                    return
                card = self.deck[card_index]
                pile = self.tableau_piles[col]
                
                if row == 5 or (row == 4 and col >= 5):
                    card.face_up = True
                else:
                    card.face_up = False
                    
                pile.add_card(card)
                card_index += 1
                
        remaining_cards = self.deck[card_index:]
        self.stock_pile.clear()
        for card in remaining_cards:
            card.face_up = False
            self.stock_pile.add_card(card)
            
    def deal_from_stock(self):
        if not GameRules.can_deal(self.stock_pile, self.tableau_piles):
            return False
            
        for i, pile in enumerate(self.tableau_piles):
            if self.stock_pile.cards:
                card = self.stock_pile.get_top_card()
                self.stock_pile.remove_card(card)
                card.face_up = True
                pile.add_card(card)
                
                self._check_for_sequences(pile)
                
        self.moves += 1
        self._save_state()
        return True
    
    def _check_for_sequences(self, pile):
        has_sequence, sequence_card = GameRules.has_complete_sequence(pile)
        if has_sequence:
            sequence = GameRules.remove_complete_sequence(pile, sequence_card)
            for foundation_pile in self.foundation_piles:
                if not foundation_pile.cards:
                    for card in sequence:
                        foundation_pile.add_card(card)
                    break
                    
            if pile.cards:
                top_card = pile.get_top_card()
                if not top_card.face_up:
                    top_card.face_up = True
                    
    def move_cards(self, cards, from_pile, to_pile):
        if not cards:
            return False
            
        card = cards[0]
        if not GameRules.is_valid_move(card, from_pile, to_pile):
            return False
            
        for c in cards:
            from_pile.remove_card(c)
            
        for c in cards:
            to_pile.add_card(c)
            
        if from_pile.cards:
            top_card = from_pile.get_top_card()
            if not top_card.face_up:
                top_card.face_up = True
                
        self._check_for_sequences(to_pile)
        
        self.moves += 1
        self._save_state()
        return True
    
    def _save_state(self):
        state = {
            'tableau_piles': [],
            'stock_pile': [],
            'foundation_piles': [],
            'moves': self.moves
        }
        
        for pile in self.tableau_piles:
            pile_state = []
            for card in pile.cards:
                pile_state.append({
                    'suit': card.suit,
                    'rank': card.rank,
                    'face_up': card.face_up
                })
            state['tableau_piles'].append(pile_state)
            
        for card in self.stock_pile.cards:
            state['stock_pile'].append({
                'suit': card.suit,
                'rank': card.rank,
                'face_up': card.face_up
            })
            
        for pile in self.foundation_piles:
            pile_state = []
            for card in pile.cards:
                pile_state.append({
                    'suit': card.suit,
                    'rank': card.rank,
                    'face_up': card.face_up
                })
            state['foundation_piles'].append(pile_state)
            
        if len(self.undo_stack) >= UNDO_LIMIT:
            self.undo_stack.pop(0)
        self.undo_stack.append(state)
        
    def undo(self):
        if not self.undo_stack:
            return False
            
        state = self.undo_stack.pop()
        
        for i, pile_state in enumerate(state['tableau_piles']):
            self.tableau_piles[i].clear()
            for card_state in pile_state:
                card = Card(card_state['suit'], card_state['rank'], card_state['face_up'])
                self.tableau_piles[i].add_card(card)
                
        self.stock_pile.clear()
        for card_state in state['stock_pile']:
            card = Card(card_state['suit'], card_state['rank'], card_state['face_up'])
            self.stock_pile.add_card(card)
            
        for i, pile_state in enumerate(state['foundation_piles']):
            self.foundation_piles[i].clear()
            for card_state in pile_state:
                card = Card(card_state['suit'], card_state['rank'], card_state['face_up'])
                self.foundation_piles[i].add_card(card)
                
        self.moves = state['moves']
        return True
    
    def get_hint(self):
        moves = GameRules.find_valid_moves(self.tableau_piles, self.stock_pile)
        if not moves:
            return None
            
        best_move = GameRules.get_best_hint(moves)
        if best_move:
            self.hint_data = best_move
            self.hint_timer = pygame.time.get_ticks()
            return best_move
        return None
    
    def clear_hint(self):
        self.hint_data = None
    
    def start_game(self):
        self.create_deck()
        self.shuffle_deck()
        self.deal_initial_cards()
        
        self.moves = 0
        self.start_time = time.time()
        self.elapsed_time = 0
        self.game_state = 'playing'
        self.undo_stack = []
        self.hint_data = None
        
    def update(self):
        if self.game_state == 'playing' and self.start_time:
            self.elapsed_time = int(time.time() - self.start_time)
            
        if self.hint_data:
            current_time = pygame.time.get_ticks()
            if current_time - self.hint_timer > 3000:
                self.hint_data = None
                
        self._check_game_state()
        
    def _check_game_state(self):
        if GameRules.is_game_won(self.tableau_piles, self.stock_pile, self.foundation_piles):
            self.game_state = 'won'
        elif GameRules.is_game_stuck(self.tableau_piles, self.stock_pile):
            if not self.stock_pile.cards:
                moves = GameRules.find_valid_moves(self.tableau_piles)
                if not moves:
                    self.game_state = 'stuck'
                    
    def get_formatted_time(self):
        minutes = self.elapsed_time // 60
        seconds = self.elapsed_time % 60
        return f'{minutes:02d}:{seconds:02d}'
    
    def get_card_at_position(self, pos):
        for pile in reversed(self.tableau_piles):
            if pile.contains_point(pos):
                card = pile.get_card_at_point(pos)
                if card:
                    return card, pile
                    
        if self.stock_pile.contains_point(pos):
            return None, self.stock_pile
            
        return None, None
    
    def get_pile_at_position(self, pos):
        for pile in self.tableau_piles:
            if pile.rect.collidepoint(pos):
                return pile
        return None
