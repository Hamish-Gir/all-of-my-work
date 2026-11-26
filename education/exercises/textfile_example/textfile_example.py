import os
import time
from pathlib import Path


# declaring variables
filename = Path(__file__).resolve().parent / "data.txt"
todo_list = []

# functions, be propared, theres a lot
def save_data():
    with open(filename, "w") as file:
        for item in todo_list:
            line = (str(item[0])+","+item[1]+","+item[2]+","+str(item[3]))+"\n"
            file.write(line)
def count_todo():
    count = 0
    for task in todo_list:
        if task[2] != "Complete":
            count += 1
    return count
def showMenu():
    time.sleep(1)
    os.system('clear')
    print("Welcome, what would you like to do?")
    print("\033[1;31m1)\033[0m add more items | \033[1;31m2)\033[0m mark item as complete")
    print("\033[1;31m3)\033[0m remove item    | \033[1;31m4)\033[0m update details")
    print("\033[1;31m5)\033[0m view todo list | \033[1;31m6)\033[0m view completed tasks")
    print("\033[1;31m7)\033[0m view all tasks |")
    print("                 \033[1;31m99)\033[0m leave")

    user_choice = int(input("Choose (1->6, or 99, the bold red text): "))
    return user_choice
def load_data():
    with open(filename, "r") as file:
        for line in file:
            line = line.strip()
            raw_data = line.split(",")
            to_do_item = [int(raw_data[0]), raw_data[1], raw_data[2], int(raw_data[3])]
            todo_list.append(to_do_item)
def show_tasks(mode):
    for task in todo_list:
        if mode == "all":
            print(task)
        elif mode == "complete":
            if task[2] == "Complete":
                print(task)
        elif mode == "todo":
            if task[2] != "Complete":
                print(task)
def prepwork(): # non–manditory but it does clean up code a tiny bit~
    load_data()

    print(f"I have {count_todo()} items on my todo list!")
def add_item():
    details = input("Please enter task details: ")
    status = input("Status (Not Started, In Progress, or Complete): ")
    time = int(input("How many minutes will this take: "))
    item_num = todo_list[-1][0] + 1
    record = [item_num, details, status, time]
    todo_list.append(record)
    print(f"Item Number {item_num} has been successfully added!")
def find_index(item_no):
    for index in range(len(todo_list)):
        item = todo_list[index]
        if item[0] == item_no:
            return index
def remove_item():
    show_tasks("all")
    item_num = int(input("What item index would you like to remove?: "))
    index = find_index(item_num)

    item_to_remove = todo_list[index]
    todo_list.remove(item_to_remove)
    print(f"item num {item_num} removed from list!")
def update_item(mode):
    show_tasks("all")
    item_num = int(input("which item number would you like to update?: "))
    index = find_index(item_num)
    if mode == "details": # item[1]
        details = input("Enter updated task details: ")
        todo_list[index][1] = details
    elif mode == "status": # item[2]
        status = input("Enter updated task status (Not Started, In Progress, or Complete): ")
        todo_list[index][2] = status
    else:
        print("invalid")

    print(f"Item number {item_num} has been updated successfully!")



# the main program
prepwork()
user_choice = 0
while user_choice != 99:
    user_choice = showMenu()
    
    # manipulating the list
    if user_choice == 1:
        print("add more items")
        add_item()
    elif user_choice == 2:
        print("mark item as complete")
        update_item("status")
    elif user_choice == 3:
        print("remove item")
        remove_item()
    elif user_choice == 4:
        print("update details")
        update_item("details")
    
    # viewing the list
    elif user_choice == 5:
        print("view todo list")
        show_tasks("todo")
    elif user_choice == 6:
        print("view completed tasks")
        show_tasks("complete")
    elif user_choice == 7:
        print("view all tasks")
        show_tasks("all")
    
    # closing the program
    elif user_choice == 99:
        save_data()
        print("saving data...  do not shut off the computer")
        print("exiting program")
    
    
    else:
        print(f"Menu item: {user_choice} not valid, please choose 1->6 or 99")