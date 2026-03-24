import tkinter as tk
from tkinter import ttk
from tkinter.font import Font
from queue import Queue
import threading


class Message :
    def __init__( self, text ) :
        self.text = text


class GameScreen( tk.Text ) :
    def __init__( self, *args, **kwargs ) :
        super().__init__( *args, **kwargs )

        self.configure(
            bg = 'red',
            fg = 'yellow',
            insertbackground = 'white',
            font = Font( size = 18, family = 'Mono' ),
            height = 15
        )

        self.on_enter_callback = None

        self.prompt = ''
        self.player_input = ''
        self.event = threading.Event()
        self.message_queue : Queue[ Message ] = Queue()

        self._set_bindings()
        self.add_text( self.prompt )

    def add_text( self, text : str ) :
        self.insert( tk.END, text )

    def read_input( self ) :
        line_number = self._get_caret_line_number()
        start_column_number = len( self.prompt )
        start_index = f'{line_number}.{start_column_number}'

        self.player_input = self.get( start_index, 'end-1c' )

    def _on_message_sent( self ) :
        m = self.message_queue.get()
        self.add_text( m.text )

    def _on_backspace( self ) :
        line_number = self._get_caret_line_number()
        column_number = len( self.prompt )

        if self._get_caret_column_number() <= len( self.prompt ) :
            return 'break'

    def _on_left_arrow( self ) :
        if self._get_caret_column_number() <= len( self.prompt ) :
            return 'break'

    def _set_bindings( self ) :
        self.bind( '<<MessageSent>>', lambda e : self._on_message_sent() )
        self.bind( '<Return>', lambda e : self.on_enter_callback() )
        self.bind( '<BackSpace>', lambda e : self._on_backspace() )
        self.bind( '<Left>', lambda e : self._on_left_arrow() )
        self.bind( '<Up>', lambda e : 'break' )

        # Tests
        # self.bind( '<Control-BackSpace>', lambda e : print( self._get_caret_line_number() ) )

    def _get_caret_line_number( self ) :
        index_str = self.index( tk.INSERT )

        return int( index_str.split( '.' )[ 0 ] )

    def _get_caret_column_number( self ) :
        index_str = self.index( tk.INSERT )

        return int( index_str.split( '.' )[ 1 ] )

