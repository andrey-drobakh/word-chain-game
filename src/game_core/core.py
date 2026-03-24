import abc
from enum import Enum, auto


class InputWaitingStatus( Enum ) :
    NONE = auto()
    PLAYER_NAMES = auto()
    WORD = auto()


class InputData :
    def __init__(
            self,
            status : InputWaitingStatus = InputWaitingStatus.NONE ) :
        self.wait_status = status


class AbstractGameInputDataManager( abc.ABC ) :
    """
    Provides data to/for the game.
    """

    def __init__( self ) :
        super().__init__()

        self.auto_output = False
        self.input_data = InputData()

    def configure( self, auto_output : bool ) :
        self.auto_output = auto_output

    @abc.abstractmethod
    def get_player_names( self ) -> list :
        pass

    @abc.abstractmethod
    def get_next_word( self ) -> str :
        pass


class AbstractGameOutputDataManager( abc.ABC ) :
    """
    Gets data from the game.
    """

    @abc.abstractmethod
    def write_player_names_prompt( self, prompt : str ) :
        pass

    @abc.abstractmethod
    def write_player_names( self, player_names : list ) :
        pass

    @abc.abstractmethod
    def write_prompt( self, prompt : str ) :
        pass

    @abc.abstractmethod
    def write_player_input( self, player_input : str ) :
        pass

    @abc.abstractmethod
    def write_move_info( self, info : str ) :
        pass

    @abc.abstractmethod
    def write_game_result( self, result : str ) :
        pass
