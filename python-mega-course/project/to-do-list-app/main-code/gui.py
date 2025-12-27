import functions

#window, button is not exists by default in python for this we have call named Tkinter or third party modules
import FreeSimpleGUI as sg

label = sg.Text("Type in a To-Do")
input_box = sg.InputText(tooltip="Enter To-Do", key="todo")
add_button = sg.Button("Add")
# window = sg.Window("My To-Do App", layout=[[label, input_box]])
window = sg.Window("My To-Do App",
                   layout=[[label],
                           [input_box , add_button]],
                           font=('Helvetica', 13))#each list inside the lish showing row
while True:
  event, values = window.read()  #it displays windopws on the screen
  print(event)
  print(values)
  
  match event:
    case "Add":
      todos = functions.get_todos()
      new_todo = values['todo'] + "\n"
      todos.append(new_todo)
      functions.write_todos(todos)
      
    case sg.WIN_CLOSED:
      break
  
window.close() #it closes the window when we click on button