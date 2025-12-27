import functions

#window, button is not exists by default in python for this we have call named Tkinter or third party modules
import FreeSimpleGUI as sg

label = sg.Text("Type in a To-Do")
input_box = sg.InputText(tooltip="Enter To-Do")
add_button = sg.Button("Add")
# window = sg.Window("My To-Do App", layout=[[label, input_box]])
window = sg.Window("My To-Do App", layout=[[label], [input_box , add_button]])#each list inside the lish showing row
window.read()  #it displays windopws on the screen
window.close() #it closes the window when we click on button