def print_sorted_list():
    print("sorted list")

def search_list():
    global data_set
    target = int(input("what number are you looking for?: "))

    index = 0
    for item in data_set:
        if item == target:
            print("found")
            print(f"index: {index}")
            return
        index = index + 1
    print("not found")

data_set = [4,7,12,32,1]

running = True





while running:
    print("---------------------------------------------------------------")
    print("1 - Pring sorted List | 2 - Search for item and print its index")
    print("99 - exit")
    print("---------------------------------------------------------------")
    user_choice = int(input("Choice: "))

    if user_choice == 1:
        print_sorted_list()
    
    elif user_choice == 2:
        search_list()
    
    elif user_choice == 99:
        running = False
    
    else:
        print("invalid selection")