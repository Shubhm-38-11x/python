task1= []

while True:
    s1 = input("add/view/remove/quit: ").strip().lower()
    
    if s1 == "add":
        task = input("Task: ")
        task1.append(task)
    elif s1 == "view":
        for i, t in enumerate(task1):
            print(f"{i+1}. {t}")
    elif s1 == "remove":
        i = int(input("Task number to remove: ")) - 1
        if 0 <= i < len(task1):
            task1.pop(i)
        else:
            print("Invalid number.")
    elif s1 == "quit":
        break
    else:
        print("Unknown command.")
