import tkinter as tk
from tkinter import ttk
from tkinter.font import Font


class TerminalEntry( tk.Entry ) :
    def __init__( self, *args, **kwargs ) :
        super().__init__( *args, **kwargs )

        self.configure(
            font = Font( size = 16 ),
            background = 'brown',
            foreground = 'yellow',
            insertbackground = 'white'
        )

        self.prompt = '> '
        self.insert( 0, self.prompt )

        self._set_bindings()

    def _set_bindings( self ) :
        self.bind( '<FocusIn>', lambda e : self._clear_selection() )
        self.bind( '<BackSpace>', lambda e : self._on_backspace() )

    def _clear_selection( self ) :
        # print( 'terminal entry : clear selection' )
        self.select_clear()

    def _on_backspace( self ) :
        if self.index( tk.INSERT ) == len( self.prompt ) :
            return 'break'


class TerminalFrame( tk.Frame ) :
    def __init__( self, *args, **kwargs ) :
        super().__init__( *args, **kwargs )

        self.columnconfigure( 0, weight = 1 )
        self.rowconfigure( 0, weight = 1 )
        self.rowconfigure( 1, weight = 1 )

        self.entry = TerminalEntry( self )
        self.entry.grid(
            row = 0,
            column = 0,
            sticky = 'news'
        )

        self.status_bar = ttk.Label(
            self,
            font = Font( size = 16 ),
            background = 'green'
        )
        self.status_bar.grid(
            row = 1,
            column = 0,
            sticky = 'news'
        )

