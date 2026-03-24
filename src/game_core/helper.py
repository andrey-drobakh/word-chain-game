import random
import string
from enum import Enum, auto

from . import core


class StandardGameInputDataManager( core.AbstractGameInputDataManager ) :
    def __init__( self ) :
        super().__init__()

    def get_player_names( self ) -> list :
        if self.input_data.wait_status == core.InputWaitingStatus.PLAYER_NAMES :
            return input().split()

    def get_next_word( self ) -> str :
        return input()


class StandardGameOutputDataManager( core.AbstractGameOutputDataManager ) :
    def write_player_names_prompt( self, prompt : str ) :
        print( prompt, end = '' )

    def write_prompt( self, prompt : str ) :
        print( prompt, end = '' )

    def write_move_info( self, info : str ) :
        print( info, end = '' )

    def write_game_result( self, result : str ) :
        print( result, end = '' )

    def write_player_input( self, player_input : str ) :
        print( player_input )

    def write_player_names( self, player_names : list ) :
        print( *player_names )


class WordStatus( Enum ) :
    VALID = auto()
    INVALID_MANY_WORDS = auto()
    INVALID_ONE_WORD_BUT_INCORRECT = auto()


class WordData :
    def __init__( self, text ) :
        self.text = text
        self.status = None


class Tester( core.AbstractGameInputDataManager ) :
    def __init__(
            self,
            player_names : list[ str ],
            max_move_count,
            player_inputs : list = None
    ) :
        super().__init__()

        self._player_names = player_names
        self._max_move_count = max_move_count
        self._player_inputs = player_inputs

        self._player_input_index = 0
        self._move_count = 0
        self._last_word = None

    def get_player_names( self ) -> list :
        return self._player_names

    def get_next_word( self ) -> str :
        if self._move_count == self._max_move_count :
            return '.'

        word = ''
        if self._player_inputs :
            if self._player_input_index < len( self._player_inputs ) :
                word = self._player_inputs[ self._player_input_index ]
                self._player_input_index += 1
            else :
                word = '.'
        else :
            count = random.choice( (4, 5, 6, 7) )

            beg = self._last_word[ -1 ] if self._last_word else 'a'
            word = self._create_random_word( count, beg = beg )
            self._last_word = word

        self._move_count += 1

        return word

    @staticmethod
    def _create_random_word( size, beg = None, end = None ) -> str :
        word = ''.join( random.choices(
            list( string.ascii_lowercase ),
            k = size ) )

        if beg :
            word = beg + word[ 1 : ]

        if end :
            word = word[ : -1 ] + end

        return word
