from spaceship_game import SpaceshipGame


def show_status(game):
    print()
    print(f'  State            : {game.state}')
    print(f'  Health           : {game.health}/{game.MAX_HEALTH}')
    print(f'  Completed levels : {game.completed_levels}/{game.TOTAL_LEVELS}')
    print()


def show_action(description):
    print('-' * 55)
    print(f'ACTION: {description}')
    print('-' * 55)


def show_title(title):
    print()
    print('=' * 55)
    print(title.center(55))
    print('=' * 55)
    print()


if __name__ == '__main__':
    show_title('LOSING EXAMPLE')
    game = SpaceshipGame()
    show_status(game)

    show_action('Start the game')
    game.start()
    show_status(game)

    show_action('Take 30 damage')
    game.take_hit(30)
    show_status(game)

    show_action('Take 20 damage')
    game.take_hit(20)
    show_status(game)

    show_action('Try to complete a level after game over')
    game.complete_level()  # A finished game cannot advance.
    show_status(game)

    show_title('WINNING EXAMPLE')
    game = SpaceshipGame()
    show_status(game)

    show_action('Start the game')
    game.start()
    show_status(game)

    show_action('Take 30 damage')
    game.take_hit(30)
    show_status(game)

    for level in range(1, game.TOTAL_LEVELS + 1):
        show_action(f'Complete level {level}')
        game.complete_level()
        show_status(game)
