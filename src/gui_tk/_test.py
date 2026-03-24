import tkinter as tk
from tkinter import ttk
from tkinter.font import Font


def test_1() :
    def on_focus_in( event ) :
        print( f"Widget {event.widget} gained focus" )

    root = tk.Tk()

    e1 = tk.Entry( root )
    e1.pack()
    e1.bind( "<FocusIn>", on_focus_in )

    # Text widget often requires Ctrl+Tab to move focus out
    t1 = tk.Text( root, height = 5 )
    t1.pack()
    t1.bind( "<FocusIn>", on_focus_in )

    frame2 = tk.Frame( root )
    frame2.pack()

    e2 = tk.Entry( frame2 )
    e2.pack()
    e2.bind( "<FocusIn>", on_focus_in )

    root.mainloop()
