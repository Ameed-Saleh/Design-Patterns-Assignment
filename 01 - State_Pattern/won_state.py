from game_state import GameState
from typing import override


class WonState(GameState):
    def __init__(self) -> None:
        super().__init__('Game over - won')

    @override
    def start(self, game) -> GameState:
        print('Game over. You won!')
        return self

    @override
    def take_hit(self, game, damage: int) -> GameState:
        print('Game over. You won!')
        return self

    @override
    def complete_level(self, game) -> GameState:
        print('Game over. You won!')
        return self
