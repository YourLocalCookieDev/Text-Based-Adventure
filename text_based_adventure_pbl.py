import os

def intro():
    os.system("clear")
    print("""
    Welcome to The Haunted Hotel Text-Based Adventure\n
    You are a theif who has lockpicked the front entrance to a home and has entered the foyer of the house
    After you enter the foyer the door slams behind you and locks you inside
    Attempt to escape the home\n\n
    --- THE FOYER ---\n\n
    The foyer has stairs to the second floor, a door to the basement, and an entrance to the living room
    ⬇️  Enter the basement: 'A'
    ⬆️  Enter the upstairs: 'B'
    🛋️  Enter the livng room: 'C'
    """)
    choice = input("Where do you go? ").lower()
    if choice == 'a':
        basement()
    elif choice =='b':
        floor_2()
    elif choice =='c':
        living_room()
    else:
        print("Please input a correct response")
        intro()
def floor_2():
    os.system("clear")
    print("""
    --- THE UPSTAIRS ---\n\n
    You go upstairs and are greeted with an empty hallway\n
    The hallway is nearly completly empty excluding the stairs and a singular door oppisite to the stairway
    🛏️  Enter the bedroom: 'A'
    ⏩ Walk down the long hallway: 'B'
    """)
    choice = input("Where do you go? ").lower() 
    if choice == 'a':
        bedroom()
    elif choice =='b':
        long_hall()
    else:
        print("Please input a correct response")
        floor_2()
def living_room():
    os.system("clear")
    print("""
    --- THE LIVING ROOM ---\n\n
    You walk foward into the living room\n
    The living room is a typical living room with a door to the kitchen and a TV
    📺 Watch TV: 'A'
    🍽️  Move to the kitchen: 'B'
    """)
    choice = input("Where do you go? ").lower()
    if choice == 'a':
        lose("You watch youtube on the TV for 67 hours, and then die of Brainrot")
    elif choice =='b':
        kitchen()
    else:
        print("Please input a correct response")
        living_room()
def kitchen():
    os.system("clear")
    print("""
    --- THE KITCHEN ---\n\n
    You walk into the kitchen\n
    The kitchen is supprisingly empty, lacking any appliances, it does have cabinents and a counter.
    🗄️  Open cabinent: 'A'
    🗄️  Look on the counter: 'B'
    """)
    choice = input("Where do you go? ").lower()
    if choice == 'a':
        lose("You open the cabinent and see a spider, you are scared to death")
    elif choice =='b':
        win("You find a key on the counter and go to the front door to try it out, but it doesn't work. You kick the door down.")
    else:
        print("Please input a correct response")
        kitchen()
def bedroom():
    os.system("clear")
    print("""
    --- THE BEDROOM ---\n\n
    You go through the the door and enter the bedroom\n
    The bedroom looks stuningly like you own, down to the singular window and bed position
    🪟  Escape through the window: 'A'
    💤 Sleep in the bed: 'B'
    🔒 Walk to the safe: 'C'
    """)
    choice = input("Where do you go? ").lower()  
    if choice == 'a':
        lose("You open the window and you close your eyes while you jump out, you never open your eyes again")
    elif choice =='b':
        win("You decide to get some rest, and get into the bed. You fall asleep, and when you wake you are safe in your own bed")
    elif choice =='c':
        safe()
    else:
        print("Please input a correct response")
        bedroom()
def safe():
    os.system("clear")
    print("""
    --- THE SAFE ---\n\n
    You walk up to the safe\n
    The safe is medium sized and metal, it has a digital face and input for 4 numbers
    🔐 Unlock the safe using the correct passcode: 'xxxx'
    ⏪ Go back: 'Leave'
    """)
    choice = input("What do you do? ").lower()  
    if choice == '0412':
        win("You open the safe, find $100,000,000, and a key to the front door")
    elif choice =='leave':
        bedroom()
    else:
        print("Please input the correct code")
        safe()
def long_hall():
    os.system("clear")
    print("""
    --- THE HALLWAY ---\n\n
    You walk down the hall\n
    The hallway remains completely blank, and seemingly endless.
    ⏩ Walk further: 'A'
    ⏪ Look back: 'B'
    """)
    choice = input("Where do you go? ").lower()  
    if choice == 'a':
        lose("You walk down the hallway further, and further. You never reach the end, and are trapped for eternity")
    elif choice =='b':
        lose("You look back but are unable to see where, you came from. You start running, but never find anything, and are trapped for eternity")
    else:
        print("Please input a correct response")
        bedroom()
def basement():
    os.system("clear")
    print("""
    --- THE BASEMENT ---\n\n
    You walk down the stairs and enter the basement\n
    The basment is cold and damp. There is a shrine in the corner of the basement, and a small window
    🖼️  Approch Shrine: 'A'
    🪟  Crawl through the window: 'B'
    """)
    choice = input("Where do you go? ").lower()
    if choice == 'a':
        shrine()
    elif choice =='b':
        win("You crawl through the window and run far from the house, never looking back.")
    else:
        print("Please input a correct response")
        basement()
def shrine():
    os.system("clear")
    print("""
    --- THE SHRINE ---\n\n
    You walk to the shrine\n
    The shrine has a photograph of a strange monster in a suit with a TV head and long nose, there is also an incantation on the shrine
    📖 Recite incantation: 'A'
    ⏪ Ignore and go back: 'B'
    """)
    choice = input("Where do you go? ").lower()
    if choice == 'a':
        lose("You are transported to the monsters domain and are forced to play a gameshow for all of eternity")
    elif choice =='b':
        basement()
    else:
        print("Please input a correct response")
        shrine()
def win(reason):
    os.system("clear")
    print(reason)
    print("You have succesfully escaped the house, congrats! 🎉\n")
    choice = input("Do you want to play again?\n✅ Yes ('Y')\n❌ No ('N') ").lower()
    if choice == 'y':
        intro()
    elif choice =='n':
        os.system("clear")
        print("Thanks for playing")
    else:
        win("\nPlease input a correct response")
def lose(reason):
    os.system("clear")
    print(reason)
    print("You have failed to escape the house 💀\n")
    choice = input("Do you want to play again?\n✅ Yes ('Y')\n❌ No ('N') ").lower()
    if choice == 'y':
        intro()
    elif choice =='n':
        os.system("clear")
        print("Thanks for playing")
    else:
        lose("\nPlease input a correct response")
intro()
