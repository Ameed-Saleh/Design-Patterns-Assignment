from game_state import GameState
from new_game_state import NewGameState


class SpaceshipGame:
    MAX_HEALTH = 50
    DANGER_HEALTH = 20
    TOTAL_LEVELS = 3

    def __init__(self) -> None:
        self.health: int = self.MAX_HEALTH
        self.completed_levels: int = 0
        self._state: GameState = NewGameState()

    @property
    def state(self) -> GameState:
        return self._state

    def start(self) -> None:
        self._state = self._state.start(self)

    def take_hit(self, damage: int) -> None:
        if damage <= 0:
            raise ValueError('Damage must be positive')
        self._state = self._state.take_hit(self, damage)

    def complete_level(self) -> None:
        self._state = self._state.complete_level(self)
