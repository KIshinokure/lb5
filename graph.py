import os
os.environ['TCL_LIBRARY'] = r'C:\Users\doza\AppData\Local\Programs\Python\Python313\tcl\tcl8.6'
os.environ['TK_LIBRARY'] = r'C:\Users\doza\AppData\Local\Programs\Python\Python313\tcl\tk8.6'

import tkinter as tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

root = tk.Tk()
root.title("График")

fig = Figure()
ax = fig.add_subplot(111)
ax.plot([0,1,2,3], [0,1,0,1])
ax.set_title("График")

canvas = FigureCanvasTkAgg(fig, root)
canvas.draw()
canvas.get_tk_widget().pack()

root.mainloop()