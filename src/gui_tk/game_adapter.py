from src.game_core import game, core
from .game_screen import \
    GameScreen, \
    Message

from threading import Thread


class GameScreenIDM( core.AbstractGameInputDataManager ) :
    def __init__( self, game_screen : GameScreen ) :
        super().__init__()

        self._gs = game_screen

    def get_next_word( self ) -> str :
        self._gs.event.wait()
        # Here, the 'Enter' key is just pressed.
        self._gs.event.clear()

        return self._gs.player_input

    def get_player_names( self ) -> list :
        self._gs.event.wait()
        # Here, the 'Enter' key is just pressed.
        self._gs.event.clear()

        return self._gs.player_input.split()

    def on_enter_callback( self ) :
        # 1. Do work
        # 2. Notify Game Thread that "Enter" is pressed

        self._gs.read_input()
        self._gs.event.set()


class GameScreenODM( core.AbstractGameOutputDataManager ) :
    def __init__( self, game_screen : GameScreen ) :
        super().__init__()

        self._gs = game_screen

    def write_player_names_prompt( self, prompt : str ) :
        self._gs.prompt = prompt
        self._send_message_to_game_screen( prompt )

    def write_player_names( self, player_names: list ) :
        pass

    def write_prompt( self, prompt: str ) :
        self._gs.prompt = prompt
        self._send_message_to_game_screen( prompt )

    def write_player_input( self, player_input : str ) :
        self._send_message_to_game_screen( player_input + '\n' )

    def write_move_info( self, info: str ) :
        self._send_message_to_game_screen( info )

    def write_game_result( self, result: str ) :
        self._send_message_to_game_screen( result )

    def _send_message_to_game_screen( self, data : str ) :
        self._gs.message_queue.put( Message( data ) )
        self._gs.event_generate( '<<MessageSent>>' )


class GameAdapter :
    def __init__( self, game_screen : GameScreen ) :
        self._gs = game_screen
        self._t = Thread( target = self._run, daemon = True )
        self._idm = GameScreenIDM( self._gs )
        self._idm.configure( auto_output = True )
        self._odm = GameScreenODM( self._gs )

    def run_game( self ) :
        self._t.start()

    def _run( self ) :
        print( 'game started ...' )
        game.run_game( self._idm, self._odm )
        print( '... game stopped!' )

    def on_enter_callback( self ) :
        self._idm.on_enter_callback()
