# todo console application
# todo1= input("Enter a todo: ")
# todo2= input("Enter a todo: ")
# todo3= input("Enter a todo: ")
# todos=[]
# import functions ----- isse har jagah read and write mein function.read_todo()
# abh in my function file agar 50 functions hote and in todoCLI i am using only 2 toh from keyword is better
from functions import read_todo , write_todo
import time
now = time.strftime("%b %d , %Y , %H:%M:%S")
print(now)
while True: #humesha hi condition is true toh yeh infinitely chalta rahega
    user_action = input("Please enter add, show, edit, delete or exit: ")
    user_action= user_action.strip() #pakka karna hota hai
    # if user_action == "add":
    #     todo = input("Enter a todo: ")
    #     todos.append(todo)
    # elif user_action=="show":
    #     print(todos)
    # elif user_action=="exit":
    #     break
    # else:
    #     print("No match case")
    # match user_action:
    #     case "add":
    #         with open("todo.txt" , "r") as file: #with se no need to use file.close()
    #             todos= file.readlines()
    #         todo = input("Enter a todo: ") + "\n"
    #         todos.append(todo)
    #         with open("todo.txt" , "w") as file:
    #             file.writelines(todos)
    #     case "show":
    #         with open("todo.txt", "r") as file:
    #             todos = file.readlines()
    #
    #         # todos = [i.strip("\n") for i in todos]
    #         # print(todos)
    #         for index,i in enumerate(todos):
    #             row=(f"{index+1}- {i}")
    #             row=row.strip("\n")
    #             print(row)
    #             #+1 se counting aage bhad jaayegi
    #     case "edit":
    #         with open("todo.txt", "r") as file:
    #             todos = file.readlines()
    #         # file.close()
    #         index=int(input(f"Enter index value of todo:"))-1 #-1 coz jo dikh raha hai 1 woh actually 0 hai
    #         newName=input("Enter edited todo: ") + "\n"
    #         todos[index]=newName
    #         with open("todo.txt", "w") as file:
    #             file.writelines(todos)
    #         # file.close()
    #     case "delete":
    #         with open("todo.txt", "r") as file:
    #             todos = file.readlines()
    #         index = int(input(f"Enter index value of todo:")) - 1
    #         delete_todo=todos[index]
    #         todos.pop(index)
            # print(f"{delete_todo} , successfully removed")
        #     with open("todo.txt", "w") as file:
        #         file.writelines(todos)
        #
        # #     variable "to-do" mat karna ...that name isnt stored anywhere toh woh by default har baar last wale ko remove karega irrespective of the index entered
        # case "exit":
        #     break
        # case _:
        #     print("No match case")

    if user_action.startswith("add"):
        # if user types add then we enter this block
        todos =read_todo()
        todo = user_action[4:]+"\n" #takes the text user wrote after add and then end the line
        todos.append(todo)
        write_todo(todos,)
        print(todos)
    elif user_action.startswith("show"):
        todos=read_todo()
        for index,i in enumerate(todos):
            row=(f"{index+1}- {i}")
            row=row.strip("\n")
            print(row)
    elif user_action.startswith("edit"):
        try:
            todos = read_todo()
            todo1=int(user_action[5:]) -1 # get the number typed after edit and covert to int
            newTodo = input("Enter a new todo: ") +"\n" # new text and newline
            todos[todo1]= newTodo
            write_todo(todos,)
        except ValueError: # if user typed something that cannot be turned into number "edit abc'
            print("Please enter a number after edit")
        except IndexError: # if user gave a number that doesnt exist in the list ( we have 3 todos but user typed 4)
            print("Please enter a valid index number ")
    elif user_action.startswith("delete"):
        try:
            todos=read_todo()
            with open("todo.txt" , "r") as file:
                todos = file.readlines()
            deleteTodo = int(user_action[7:]) -1
            deletedTodo = todos[deleteTodo]
            todos.pop(deleteTodo)
            write_todo(todos )
        except ValueError:
            print("please enter a number after deletion")
        except IndexError:
            print("please enter a valid index number")
    elif user_action.startswith("exit"):
        break
    else:
        print("no match found")





