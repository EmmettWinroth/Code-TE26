import random
import time
print("\n\n\n")
bag = []
membag = []
mem = ""
spot = 0
action = ""
print("\033[0m-------------------------------------------")
while True:

    action = input(f"\033[93m[C] Check inventory\n"
    "\033[92m[A] Add to Inventory\n"
    "\033[94m[S] Search Inventory\n"
    "\033[91m[R] Remove\n"
    "\033[95m[X] RANDOM!\n"
    "\033[90m[Q] Quit\n\033[0m").lower()
    print("\033[0m-------------------------------------------")
    action = action[0]
    if action == "c":
        print("\033[93m",bag,"\033[0m")
    elif action == "r":
        mem = input("\033[91mWhat you want to remove: ")
        if mem.lower() in bag:
            spot = bag.index(mem.lower())
            bag.pop(spot)
            print(f"{mem} Removed.\033[0m")
    elif action == "a":
        mem = input("\033[92mWhat would you like to add: \033[0m")
        bag.append(mem.lower())
        mem = ""
    elif action == "s":
        mem = input("\033[94mWhat are you looking for: ")
        if mem.lower() in bag:
            spot = bag.index(mem.lower())
            print(f"{mem} found at index: {spot}")
        else:
            print(f"Could not find: {mem}\033[0m")
    elif action == "x":
        rand = random.randint(1,100)
        print("\033[95m",rand)
        if 100 > rand and rand >= 75:
            print("|\\---/|\n"
                  "| o_o |\n"
                  " \\_^_/\n"
                  "  Cat!\n")
        elif rand == 1:
            bag = []
            print("Bag cleared!")
        elif rand == 75 > rand and rand >= 50:
            bag = bag.sort()
            print("Bag sorted!")
        else:
            print("Bag contents duplicated!")
            for i in range(int(len(list(bag)))):
                mem = bag[i]
                membag.append(mem)
                membag.append(mem)
            bag = membag.copy()


    elif action == "q":
        print("\033[90mQuitting...\033[0m")
        time.sleep(1)
        print("\n\n\n\n\n\n\n\n\n\n")
        break
    else:        
        print("\033[91mNot valid action.")    