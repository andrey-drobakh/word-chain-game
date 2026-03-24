import tkinter as tk
from tkinter import ttk

from .terminal_frame import TerminalFrame
from .game_screen import GameScreen
from .game_adapter import GameAdapter

from . import _test


class Application( tk.Tk ) :
    def __init__( self, *args, **kwargs ) :
        super().__init__( *args, **kwargs )

        self.title( 'Word Chain Game' )
        # self.geometry( '1300x800' )

        self.bind( '<Escape>', lambda e : self._close() )
        # self.bind_class( 'Text', '<Control-slash>', lambda e : self._set_focus_on_terminal_entry() )

        self.columnconfigure( 0, weight = 1 )
        self.rowconfigure( 0, weight = 1 )

        main_frame = tk.Frame( self, bg = 'green' )
        main_frame.grid( row = 0, column = 0, sticky = 'news' )
        main_frame.columnconfigure( 0, weight = 1 )
        main_frame.rowconfigure( 0, weight = 1 )
        main_frame.rowconfigure( 1, weight = 2 )

        self.game_screen = GameScreen( main_frame )
        self.game_screen.grid(
            row = 0,
            column = 0,
            sticky = 'nsew',
            padx = 10, pady = 10,
        )
        self.game_screen.focus_set()

        self.terminal_frame = TerminalFrame( main_frame )
        self.terminal_frame.grid(
            row = 1,
            column = 0,
            sticky = 'ews'
        )

        self.game_adapter = GameAdapter( self.game_screen )
        self.game_screen.on_enter_callback = self.game_adapter.on_enter_callback

    def run( self ) :
        self.game_adapter.run_game()

        self.update_idletasks()

        print( 'UI opened ...' )
        self.mainloop()
        print( '... UI closed!' )

    def _close( self ) :
        self.destroy()

    def _set_focus_on_terminal_entry( self ) :
        self.terminal_frame.entry.focus_set()


if __name__ == '__main__' :
    # _test.test_1()
    pass

