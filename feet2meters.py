#import Tk in the 'recomended' way and import ttk for themed widgets
from tkinter import *
from tkinter import ttk


class FeetToMeters:

    def __init__(self, root):

        root.title("Feet to Meters") #setting main window title

#creat a frame widget which will hold our content
        mainframe = ttk.Frame(root, padding="3 3 12 12")
        mainframe.grid(column=0, row=0, sticky=(N, W, E, S))
        root.columnconfigure(0, weight=1) #fits it fully to resized windows
        root.rowconfigure(0, weight=1)
       
        # creating the feet entry portion in the mainframe widget and its size and position
        self.feet = StringVar()
        feet_entry = ttk.Entry(mainframe, width=7, textvariable=self.feet)
        feet_entry.grid(column=2, row=1, sticky=(W, E))
        self.meters = StringVar()

# create the other widgets and place them (labels and buttons)
# the textvariable= call is important because it auto updates when the widget entry gets changed
        ttk.Label(mainframe, textvariable=self.meters).grid(column=2, row=2, sticky=(W, E))
        ttk.Button(mainframe, text="Calculate", command=self.calculate).grid(column=3, row=3, sticky=W)

        ttk.Label(mainframe, text="feet").grid(column=3, row=1, sticky=W)
        ttk.Label(mainframe, text="is equivalent to").grid(column=1, row=2, sticky=E)
        ttk.Label(mainframe, text="meters").grid(column=3, row=2, sticky=W)


#The first part walks through all of the widgets contained within our content frame and adds a little bit of padding around each so they aren't so scrunched together. (We could have added these options to each grid call when we first put the widgets onscreen, but this is a nice shortcut.)

#put the focus on our entry widget. That way, the cursor will start in that field, so users don't have to click on it before starting to type.

#tells Tk that if a user presses the Return key (Enter on Windows), it should call our calculate routine, the same as if they pressed the Calculate button.
        for child in mainframe.winfo_children(): 
            child.grid_configure(padx=5, pady=5)

        feet_entry.focus()
        root.bind("<Return>", self.calculate)
        
#does the alctual calculation        
    def calculate(self, *args):
        try:
            value = float(self.feet.get())
            self.meters.set(int(0.3048 * value * 10000.0 + 0.5)/10000.0)
        except ValueError:
            pass

root = Tk() # setting up main window
FeetToMeters(root) #call the program
root.mainloop() # sets it as a loop allows it to be interactive