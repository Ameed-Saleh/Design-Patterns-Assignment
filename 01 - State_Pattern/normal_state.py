from game_state import GameState
from typing import override


class NormalState(GameState):
    def __init__(self) -> None:
        super().__init__('Normal')

    @override
    def start(self, game) -> GameState:
        print('Game is already running!')
        return self

    @override
    def take_hit(self, game, damage: int) -> GameState:
        from danger_state import DangerState
        from lost_state import LostState

        game.health = max(0, game.health - damage)
        print(f'Hit! Health: {game.health}')
        if game.health == 0:
            return LostState()
        if game.health <= game.DANGER_HEALTH:
            return DangerState()
        return self

    @override
    def complete_level(self, game) -> GameState:
        from won_state import WonState

        game.completed_levels += 1
        print(f'Completed level {game.completed_levels}!')
        if game.completed_levels == game.TOTAL_LEVELS:
            return WonState()
        return self
