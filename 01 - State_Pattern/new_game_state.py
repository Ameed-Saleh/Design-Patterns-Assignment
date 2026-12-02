from game_state import GameState
from typing import override

class NewGameState(GameState):
    def __init__(self):
        super().__init__('New game')

    @override
    def start(self, game) -> GameState:
        from normal_state import NormalState

        print("Game started!")
        return NormalState()

    @override
    def take_hit(self, game, damage: int) -> GameState:
        print('Start the game first!')
        return self

    @override
    def complete_level(self, game) -> GameState:
        print('Start the game first!')
        return self
