#importing things so it can work
import tkinter as tk
from tkinter import *
from tkinter import ttk

#setup of the window and labels
#creates the main application window
root = tk.Tk()
root.title("Age Verification")

#creates a frame for the labels
frame = tk.Frame(root, padx=0, pady=0) #the padding is 0 so the bg image can get as close to filling the whole thing as possible
frame.pack(padx=10, pady=10)

#background image (the gradient)
bg = tk.PhotoImage(file = "gray3.png") #sets the variable bg to the file chosen
label0= tk.Label(frame, text=" ",image = bg) #makes a label and sets the image to the file in bg
label0.place(x = -5,y = -5)  #positions it

#title text
welcome_label = tk.Label(frame, text="Age Verification", font=("Arial", 16, "bold"))
welcome_label.pack(pady=(10, 10))

#creates the first label
label1 = tk.Label(frame, text="Please input your year of birth and your first name (without spaces).", font=("Arial", 12))
label1.pack(padx=5, pady=5) 

#defining functions for the end
def change_age_text():
    a = ("Current", "Age:", 2024 - int(combo.get())) #sets a to say current age. i seperated the 
    #words cause it wasnt working as one string with a space between. then does 2024 - the year chosen to calculate the age
    agelabel.config(text=a) #changes the age label to be a

def change_name_text():
    n = yourname.get().title()  #sets n to say name: and the input but capitalized
    namelabel.config(text=f"Name: {n}") #changes the name label to be n. uses an f string
    
def change_age_and_name(): #instead of trying to make the verify button do 2 functions at once, it just does this one 
    #which has the other 2 inside it so they both run at the same time
    change_age_text()
    change_name_text()

#setting up the age selection
yearlist= list(range(1920, 2025)) #creates a list with all numbers from 1920 to 2024
age = tk.StringVar(root) 
options = yearlist #uses the list as options for the year of birth
combo = ttk.Combobox(frame, values=options, textvariable=age) #creates the combobox 
combo.set ("Year of birth   ") #sets the default value, aka the text that shows before you select anything
combo.pack(pady=5)

#making the name selection widget
yourname = tk.StringVar(root)
name = tk.Entry(frame, textvariable=yourname) #makes the entry widget
name.insert(0, 'First name') #insert new text at a given index
name.pack(pady=5)

#creates a button to verify when answers are put in
button = tk.Button(frame, text="Confirm", command=change_age_and_name) #runs the function to change the age and name
button.pack(pady=(7, 15))

#creates the age label 
agelabel = tk.Label(frame, text="Current Age:", font=("Arial", 12)) 
agelabel.pack(pady=5)  

#creates the name label 
namelabel = tk.Label(frame, text="Name:", font=("Arial", 12))
namelabel.pack(pady=(5, 10)) 

#runs it
root.mainloop()
