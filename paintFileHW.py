from tkinter import *

class Paint:
    DEFAULTCOLOR = "black"
    DEFAULTPENSIZE = 5.0
    
    def __init__(self):
        self.screen = Tk()
        self.screen.title("Paint App")
        self.screen.geometry("700x700")
        self.screen.config(background="white")

        self.menuBar = Menu(self.screen)
        self.file = Menu(self.menuBar, tearoff=0)
        self.file.add_command(label="New")
        self.file.add_command(label="Save")
        self.file.add_separator()
        self.file.add_command(label="Exit", command=self.screen.quit)
        self.menuBar.add_cascade(label="File", menu=self.file)
        
        self.edit = Menu(self.menuBar, tearoff=0)
        self.edit.add_command(label="Undo")
        self.edit.add_command(label="Redo")
        self.menuBar.add_cascade(label="Edit", menu=self.edit)

        self.screen.config(menu=self.menuBar)

        self.pen = Button(self.screen, text="Pen", command=self.set_pen)
        self.pen.grid(row=0, column=0, padx=5, pady=5, sticky="w")
        
        self.brush = Button(self.screen, text="Brush", command=self.set_brush)
        self.brush.grid(row=1, column=0, padx=5, pady=5, sticky="w")
        
        self.eraser = Button(self.screen, text="Eraser", command=self.set_eraser)
        self.eraser.grid(row=2, column=0, padx=5, pady=5, sticky="w")
        
        self.color = Button(self.screen, text="Color", command=self.choose_color)
        self.color.grid(row=3, column=0, padx=5, pady=5, sticky="w")
        
        self.scaler = Scale(self.screen, from_=1, to=10, orient="horizontal")
        self.scaler.grid(row=4, column=0, padx=5, pady=5, sticky="w")
        
        self.canvas = Canvas(self.screen, bg="white", width=700, height=600)
        self.canvas.grid(row=0, column=1, rowspan=5, padx=10, pady=10)

        self.setup()

        self.screen.mainloop()
        
    def setup(self):
        self.oldx, self.oldy = None, None
        self.lineWidth = self.scaler.get()
        self.color = self.DEFAULTCOLOR
        self.penSize = self.DEFAULTPENSIZE
        self.falseEraser = False
        self.activeButton = self.brush
        self.canvas.bind("<B1-MOTION>")

    def set_pen(self):
        self.activeButton = self.pen
        self.falseEraser = False
        
    def set_brush(self):
        self.activeButton = self.brush
        self.falseEraser = False
        
    def set_eraser(self):
        self.activeButton = self.eraser
        self.falseEraser = True
        
    def choose_color(self):
        pass

    def paint(self, event):
        if self.oldx and self.oldy:
            self.canvas.create_line(self.oldx, self.oldy, event.x, event.y, width=self.lineWidth, fill=self.color, capstyle=ROUND, smooth=True)
        self.oldx = event.x
        self.oldy = event.y

    def reset(self, event):
        self.oldx, self.oldy = None, None

if __name__ == "__main__":
    Paint()
