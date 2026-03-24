from src.game_core import game
from src.game_core.helper import \
    StandardGameInputDataManager, \
    StandardGameOutputDataManager, \
    Tester
from gui_tk.application import Application

import threading


standard_odm = StandardGameOutputDataManager()
tester1 = Tester(
    player_names = [ 'sam', 'bob', 'tommy' ],
    max_move_count = 50,
    player_inputs = [
        'abcd',
        'ccc',
        'ddt',
        'tiger',

        'rock',
        'king',
        'ghost',

        'tiger',
        'toucan',
    ]
)
tester2 = Tester(
    player_names = [ 'tom', 'jerry', 'hercule_poirot' ],
    max_move_count = 50,
    player_inputs = [
        'fish',
        'horse',
        'eagle',

        'elephant',
        'tiger',
        'rabbit',

        '',
        '',
        '',
        '-',
    ]
)


def run_cli() :
    standard_idm = StandardGameInputDataManager()
    standard_idm.configure( auto_output = True )

    game.run_game( standard_idm, standard_odm )


def run_tests() :
    # game.run_game( tester1, standard_odm )
    game.run_game( tester2, standard_odm )


def run_gui() :
    app = Application()
    app.run()


def run_gui_with_test() :
    app = Application()

    threading.Thread(
        target = lambda : game.run_game( tester1, app.game_adapter._odm ),
        daemon = True
    ).start()

    app.update_idletasks()
    app.mainloop()


if __name__ == '__main__' :
    # run_cli()

    # run_tests()

    run_gui()

    # run_gui_with_test()