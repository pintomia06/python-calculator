
import tkinter as tk

WIDTH = 280
HEIGHT = 370

BG = "#570019"
DISPLAY_BG = "#8c0028"
FG = "white"

#COLORES DE BOTONES

SYMBOLS = "#eb2f51"
NUMBERS = "#de1d40"
C = "#54db39"

root = tk.Tk()
root.title("Calculator")
root.geometry(f"{WIDTH}x{HEIGHT}")
root.configure(bg=BG)

display = tk.StringVar(value="0")

display_label = tk.Label(root, textvariable=display, 
                         bg=DISPLAY_BG, fg=FG, 
                         font=("Arial", 20, "bold",), height=2)

display_label.pack(fill="x", padx=10, pady=10)

#FUNCIONES

def click(btn):
    current = display.get()
    if btn == "C": 
        display.set("0")
    elif btn == "=":
        try: 
            display.set(str(eval(current)))
        except: 
            display.set("Syntax ERROR")
    else:
        if current == "0":
            display.set(btn)
        else:
            display.set(current + btn)
        
#BOTONES        

buttons = [["C", "", "", "/"],
           ["7", "8", "9", "*"],
           ["4", "5", "6", "-"],
           ["1", "2", "3", "+"],
           ["0", "", ".", "="]]

for row in buttons:
    frame = tk.Frame(root, bg=BG)
    frame.pack(fill="x", padx= 10, pady= 2)
    
    for btn in row:
        if btn in "+-*/=":
           color = SYMBOLS
        elif btn == "C":
           color = C
        else:
           color = NUMBERS
           
        b = tk.Label(frame, text=btn, font = ("Arial", 14, "bold"), 
                     bg = color, fg = FG, width= 5, 
                     height= 2, relief= "flat")
        b.bind("<Button-1>",
                        lambda e, b=btn: click(b))
        b.pack(side="left", padx= 2)
        
root.mainloop()
    