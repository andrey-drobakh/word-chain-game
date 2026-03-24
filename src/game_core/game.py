"""
    The main game logic module.
    The run_game function is intended to be the only public
    part of this module.
"""

from . import core

from enum import Enum, auto


class MoveStatus( Enum ) :
    CORRECT = auto()
    INCORRECT_TRY_AGAIN = auto()
    INCORRECT_PLAYER_LEFT = auto()


class GameStatus( Enum ) :
    PLAY = auto()
    STOP = auto()


class MoveData :
    def __init__( self ) :
        self.player_name = None
        self.status : MoveStatus = None


attempt_limit = 3
current_move_attempts = 0
last_move_is_successful = True
player_names = []
current_player_index = 0
word = ''
last_word = ''
player_input = ''
move_data = MoveData()
game_status = GameStatus.PLAY
all_words = []


def _is_player_name_valid( name : str ) -> bool :
    if not name :
        return False

    start = name[ 0 ]
    if not start.isalpha() and start != '_' :
        return False

    for ch in name :
        if not ch.isalnum() and ch not in ( '_', '-' ) :
            return False

    return True


def _is_player_names_input_valid() :
    return player_names and \
        len( player_names ) > 1 and \
        all( [ _is_player_name_valid( name ) for name in player_names ] )


def _is_word_old( word ) :
    return word in all_words


def read_player_names(
        idm : core.AbstractGameInputDataManager,
        odm : core.AbstractGameOutputDataManager ) :
    global player_names

    while not _is_player_names_input_valid() :
        idm.input_data.wait_status = core.InputWaitingStatus.PLAYER_NAMES

        odm.write_player_names_prompt( 'player names : ' )
        player_names = idm.get_player_names()

    idm.input_data.wait_status = core.InputWaitingStatus.WORD


def reset() :
    global current_player_index, last_word

    if current_player_index == len( player_names ) :
        current_player_index = 0

    if last_move_is_successful :
        last_word = word


def write_prompt( odm : core.AbstractGameOutputDataManager ) :
    name = player_names[ current_player_index ]
    odm.write_prompt( f'{name} : ' )


def _get_next_index( current_index, player_names ) :
    count = len( player_names )
    if current_index < count - 1 :
        return current_index + 1

    return 0


def read_player_input( idm : core.AbstractGameInputDataManager ) :
    global player_input

    player_input = idm.get_next_word()

    idm.input_data.wait_status = core.InputWaitingStatus.WORD


def _is_word_correct( word, last_word ) -> bool :
    if not last_word or word[ 0 ] == last_word[ -1 ] :
        return True

    return False


def _is_input_correct( player_input : str ) -> bool :
    words = player_input.split()

    if len( words ) == 1 and words[ 0 ].isalpha() :
        return True

    return False


def _remove_player() :
    global current_move_attempts

    player_names.pop( current_player_index )
    current_move_attempts = 0
    move_data.status = MoveStatus.INCORRECT_PLAYER_LEFT


def handle_player_input() :
    global current_player_index, last_move_is_successful, current_move_attempts
    global player_input, last_word, word, move_data, game_status

    player_input = player_input.strip()
    move_data.player_name = player_names[ current_player_index ]

    if player_input == '.' :
        game_status = GameStatus.STOP

        return
    elif player_input == '-' :
        _remove_player()

        return

    word = player_input

    if _is_input_correct( player_input ) \
            and _is_word_correct( word, last_word ) \
            and not _is_word_old( word ) :
        # go to next player
        current_player_index = _get_next_index( current_player_index, player_names )
        last_move_is_successful = True
        current_move_attempts = 0
        move_data.status = MoveStatus.CORRECT
        all_words.append( word )
    else :
        last_move_is_successful = False

        if current_move_attempts < attempt_limit - 1 :
            current_move_attempts += 1
            move_data.status = MoveStatus.INCORRECT_TRY_AGAIN
        else :
            _remove_player()


def write_move_message( odm : core.AbstractGameOutputDataManager ) :
    if move_data.status == MoveStatus.INCORRECT_PLAYER_LEFT :
        odm.write_move_info( f'\t{move_data.player_name} has left\n' )


def is_game_over() -> bool :
    return len( player_names ) == 1 or game_status == GameStatus.STOP


def write_results( odm : core.AbstractGameOutputDataManager ) :
    if len( player_names ) == 1 :
        name = player_names[ 0 ]
        odm.write_game_result( f'\nGame Over!\n{name} is the winner!\n' )
    elif game_status == GameStatus.STOP :
        odm.write_game_result( '\nGame interrupted! No winners.\n' )


def run_game(
        input_data_manager : core.AbstractGameInputDataManager,
        output_data_manager : core.AbstractGameOutputDataManager ) :
    idm = input_data_manager
    odm = output_data_manager

    read_player_names( idm, odm )

    if not idm.auto_output :
        odm.write_player_names( player_names )

    while not is_game_over() :
        reset()
        write_prompt( odm )
        read_player_input( idm )

        if not idm.auto_output :
            odm.write_player_input( player_input )

        handle_player_input()
        write_move_message( odm )
    write_results( odm )


if __name__ == '__main__' :
    pass
