from card import Card
from pile import Pile

class GameRules:
    @staticmethod
    def can_place_on_tableau(card, target_pile):
        if not target_pile.cards:
            return True
        target_card = target_pile.get_top_card()
        if not target_card.face_up:
            return False
        if card.get_value() != target_card.get_value() - 1:
            return False
        if card.suit != target_card.suit:
            return False
        return True
    
    @staticmethod
    def is_valid_move(card, from_pile, to_pile):
        if not card.face_up:
            return False
        if card.parent and not card.parent.face_up:
            return False
        if not card.is_valid_chain():
            return False
        if to_pile.pile_type == 'tableau':
            return GameRules.can_place_on_tableau(card, to_pile)
        return False
    
    @staticmethod
    def has_complete_sequence(pile):
        for card in pile.cards:
            if card.is_complete_sequence():
                return True, card
        return False, None
    
    @staticmethod
    def remove_complete_sequence(pile, sequence_card):
        sequence = sequence_card.get_chain()
        for card in sequence:
            pile.remove_card(card)
        return sequence
    
    @staticmethod
    def find_valid_moves(tableau_piles, stock_pile=None):
        moves = []
        
        for from_idx, from_pile in enumerate(tableau_piles):
            if not from_pile.cards:
                continue
            
            for card in from_pile.cards:
                if not card.face_up:
                    continue
                if not card.is_valid_chain():
                    continue
                
                for to_idx, to_pile in enumerate(tableau_piles):
                    if from_idx == to_idx:
                        continue
                    
                    if GameRules.is_valid_move(card, from_pile, to_pile):
                        moves.append({
                            'type': 'move',
                            'from_pile': from_idx,
                            'to_pile': to_idx,
                            'card': card,
                            'description': f'移动 {card} 从牌堆 {from_idx + 1} 到牌堆 {to_idx + 1}'
                        })
        
        for pile_idx, pile in enumerate(tableau_piles):
            if pile.cards:
                top_card = pile.get_top_card()
                if not top_card.face_up:
                    moves.append({
                        'type': 'flip',
                        'pile': pile_idx,
                        'card': top_card,
                        'description': f'翻开牌堆 {pile_idx + 1} 的顶牌'
                    })
        
        return moves
    
    @staticmethod
    def can_deal(stock_pile, tableau_piles):
        if not stock_pile.cards:
            return False
        for pile in tableau_piles:
            if not pile.cards:
                return False
        return True
    
    @staticmethod
    def get_best_hint(moves):
        if not moves:
            return None
        
        move_moves = [m for m in moves if m['type'] == 'move']
        flip_moves = [m for m in moves if m['type'] == 'flip']
        
        if move_moves:
            return move_moves[0]
        
        if flip_moves:
            return flip_moves[0]
        
        return moves[0]
    
    @staticmethod
    def is_game_won(tableau_piles, stock_pile, foundation_piles):
        total_cards = 0
        for pile in tableau_piles:
            total_cards += len(pile.cards)
        total_cards += len(stock_pile.cards)
        
        total_foundations = 0
        for pile in foundation_piles:
            total_foundations += len(pile.cards)
        
        return total_cards == 0 and total_foundations == 104
    
    @staticmethod
    def is_game_stuck(tableau_piles, stock_pile):
        moves = GameRules.find_valid_moves(tableau_piles)
        
        if moves:
            return False
        
        if stock_pile.cards:
            has_empty_pile = any(not pile.cards for pile in tableau_piles)
            if not has_empty_pile:
                return False
        
        return True
