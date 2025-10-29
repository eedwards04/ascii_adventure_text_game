import random
import sys

inventory = [] #tracks items user picks up
newEntrance = False #sets to new entrance being unlocked to false
mathLevel = 1 #initialized math levels


#MUST IMPORT RANDOM AND IMPORT SYS OR GAME WILL NOT WORK CORRECTLY
'''
INF360 - Programming in Python

Midterm Project

I,    Ella Edwards   , affirm that the work submitted for this assignment is 
entirely my own. I have not engaged in any form of academic dishonesty, including 
but not limited to cheating, plagiarism, or the use of unauthorized materials. This 
includes, but is not limited to, the use of resources such as Chegg, MyCourseHero, 
StackOverflow, ChatGPT, or other AI assistants, except where explicitly permitted 
by the instructor. I have neither provided nor received unauthorized assistance and 
have accurately cited all sources in adherence to academic standards. I understand 
that failing to comply with this integrity statement may result in consequences, 
including disciplinary actions as determined by my course instructor and outlined 
in institutional policies. By signing this statement, I acknowledge my commitment 
to upholding the principles of academic integrity.


Forgotten Tower Adventure

Description:
    This is a text-based math adventure game where players solve math equations to
    explore rooms, collect items, and battle a guardian to recover the Relic of Time.
    Helps player practice their math skills in a fun and engaging way.
    
!!!!!WARNING!!!!
    you MUST import random for the code to work without errors
    you MUST import sys for the code to work without errors
'''

def mathProblem():
    #each room is a 'level' tracked here as to know what kind of problem to give
    #each room will have an increasingly difficult math problems. 
    global mathLevel
    num1 = random.randint(1,10)
    num2 = random.randint(1,10)
    num3 = random.randint(1,10)

    while True:
        try: #try except to handle user inputing non-integer
            if mathLevel == 1:
                userChoice = input(f'What is {num1} + {num2}\n')
                answer = num1 + num2
            elif mathLevel == 2:
                userChoice = input(f'What is {num1} - {num2}\n')
                answer = num1 - num2
            elif mathLevel == 3: 
                userChoice = input(f'What is {num3} - ({num1} + {num2})\n')
                answer = num3 - (num1 + num2)
            elif mathLevel == 4:
                userChoice = input(f'What is {num1} * {num2}\n')
                answer = num1 * num2
            elif mathLevel == 5: 
                userChoice = input(f'What is {num1} * ({num2} + {num3})\n')
                answer = num1 * (num2 + num3)
            elif mathLevel == 6:
                userChoice = input(f'What is {num3} * ({num1} - {num2})\n')
                answer = num3 * (num1 - num2)
            if int(userChoice) == answer: #if answer is correct
                print('Correct!\n')
                return True
            else: #if answer is wrong
                if mathLevel != 6:
                    print('Wrong answer. Try again') #allows user to retry until they get it right
                else: #for guardian battle, penalty for wrong answer
                    return False #guardian battle  = no retry
        except ValueError:
            print('Invalid input. Please enter a number.\n')
        
def welcomeScreen(): #initial screen user sees
    print( #explains how game works and its goal
    '''
    Welcome to the Forgotten Tower Champion!
    Legends speak of a Relic of Time hidden inside, but many who enter never return.
    Your goal: solve the equations and find the Relic and escape the tower alive.

    Press ctrl + c at any time to end the game!
    '''
    )

def entranceRoom(): #entrance room
    global mathLevel
    if not newEntrance:
        mathLevel = 1
        print( #ascii design of the entrance room for better user experience. r means I can use \ in my print statement without errors or warnings in terminal
    r'''
    You stand in the Entrance Hall. The air is heavy with dust and strange runes glow faintly on the walls.
    Two doors are before you:

    ______         ______
    |    |         |    |       ___
    |    | ∴ᚱᚢᚾᛖᛊ∴ |    |      ('.')
    |   .| ~ᚠᚢᚦᚨᚱ  |   .|      <) )>
    |    |ᛖᛗᛚᛜ~ᛞᛟᛞ |    |       | |
    |    | ᚺᛉ  ᚦᚨᚱ |    |       | |

    Choices:
    - LEFT -> The Library
    - RIGHT -> The Armory
    ''')
        while True: #allows user to go through loop until a valid input is entered
            userChoice = input('Where would you like to go? LEFT or RIGHT\n').lower()
            if userChoice == 'left': #left = calls library room function
                mathProblem()
                libraryRoom()
                return
            elif userChoice == 'right': #right = calls armory room function
                mathProblem()
                armoryRoom()
                return
            else:
                print('\nInvalid option.\n') #on invalid answer. lets user try again
    else:
        print( #ascii design of unlocked entrance room for better user experience
    r''' 
    The runes on the wall glow brighter, responding to the items you carry.
    As you lift your torch, a faint outline of a hidden door appears on the stone wall.
                
    You use the amulet to unlock it.
    A low rumble fills the room as a secret passage opens.         

    _________  ______________    _________
    |       |  |\__________/|    |       |
    |       |  | |      | | |    |       | 
    |       |  | |      | | |    |       |
    |       |  | |      O | |    |       |       ___
    |      .|  | |      | | |    |      .|      ('.')
    |       |  | |      | | |    |       |      <) )>
    |       |  | |    ,'  | |    |       |       | |
    |       |  | |  ,'    | |    |       |       | |
    |       |  |_|,'______|_|    |       |      _| |_
                
    Choices
    - DESCEND into the hidden passage
    - STAY and explore later 
    ''')
        mathLevel = 3
        while True:  #allows user to go through if/else statement until inputs valid input
            userChoice = input('Where would you like to go? DESCEND or STAY\n').lower()
            if userChoice == 'descend': #descend -> calls secret passage function
                mathProblem()
                secretPassage()
            elif userChoice == 'stay': #stay -> choose to go back to library or armory
                while True:
                    userChoice = input(r'''
        Choices
        - LEFT -> The Library
        - RIGHT -> The Armory
        ''').lower()
                    if userChoice == 'left':
                        mathProblem()
                        libraryRoom()
                        return
                    elif userChoice == 'right':
                        mathProblem()
                        armoryRoom() 
                        return
                    else:
                        print('Invalid option.\n') 
            else:
                print('\nInvalid option.\n')

def libraryRoom(): #library room function
    #prints ascii design of room with instructions
    global mathLevel
    mathLevel = 1
    print(r'''
    You step into the Library. Shelves lean with ruined books.
    You notice a journal next to a single candle flickering on a desk. 

    *******************           
    *           _ _   *             
    *      .-. | | |  *                
    *    />| |_| | |  *                
    *   // | | | | |  *                
    *  //  | | | | |  *                
    * </   | | | | |  *                      )
    *******************         ____________(_)_______    
    *      _     _ _  *        /  _____     .'.     /|
    * .-. | |_  | | | *       /  /    /|    | |    /.|       
    * | |_| | |_| | | *      /  /    //     | |   //||         
    * | | | | | | | | *     /  (====|/      |_|  // ||                   
    * | | | | | | | | *    /____________________//  
    * | | | | | | | | *    | ------------------|||
    *******************    ||                  ||
                                            
                                    

    Choices:
    - SEARCH the shelves
    - READ the journal
    - RETURN to the Entrance Hall
    ''')
    while True: #loop continues until redirected elsewhere
        userChoice = input('What would you like to do? SEARCH, READ, or RETURN\n').lower()
        if userChoice == 'search':
            mathProblem()
            if 'Torch' in inventory: #if user has already searched
                print('''
    You dig through piles of rotted books. You don't see anything new.
                ''')
            else: #on first search
                print('''
    You dig through piles of rotted books until your hand strikes metal.
    You've found an old torch!
    The wood is dry, it should still burn.
    (The torch is added to your inventory.)
                  ''')
                inventory.append('Torch') #torch added to global list
        elif userChoice == 'read':
            print('''
    The journal says: 
    'Seeks the flame among forgotten words; only then will the truth be seen...'
                ''')
        elif userChoice == 'return':
            print('You leave the library and return to the Entrance Hall.')
            entranceRoom()
            return
        else:
            print('\nInvalid option\n')

def armoryRoom(): #user picks up a sword and gains 'key' to unlock new entrance room.
    global newEntrance 
    global mathLevel 
    mathLevel = 2 #updates math level
    if 'Torch' not in inventory: #if user has not added torch to inventory
        print(r'''
    The armory is cold. Rusted swords hang on the walls, and shields litter the floor.
    You are unable to see much due to the lack of light.
    
    Perhaps there is something in the library that may help.
    ''')
        while True:
            userChoice = input('Type RETURN to go back to the Entrance Hall\n').lower()
            if userChoice == 'return':
                entranceRoom()
                return
            else:
                print('Invalid option. Type RETURN.\n')
    else:   #once torch is added to inventory
        print(r'''
    The brightness from the torch allows you to see everything in the room.  
    The armory is cold. Rusted swords hang on the walls, and shields litter the floor.    
    In the corner lies a fallen suit of armor, slumped beside a locked chest.
            
        ()              
      __)(__         
      '-<>-'      _________  
        )(       /\ _______\ 
        ||      |\ /        \              
        ||      | |----;;----|         
        ||      \ |    ))    |            
        ||       \|__________|  
        \/          
                    
    Choices:
    - INSPECT the armor
    - OPEN the chest
    - RETURN to the Entrance hall
    ''')
        while True:
            userChoice = input('What would you like to do? INSPECT, OPEN or RETURN\n').lower()
            if userChoice == 'inspect': 
                if 'Key' not in inventory: #users first time inspecting, before they find key
                    mathProblem()
                    print('''
        You kneel beside the fallen armor. Inside its gauntlet, you find a small brass key.
        (The key is added to your inventory.)
                        ''')
                    inventory.append('Key') #key added to inventory
                elif 'Sword' not in inventory: #second time inspecting
                    print('''
        You search through the fallen armor. You didn't see it before, but there is an old sword,
        hidden among the armor. This may be useful later.
        (The sword is added to your inventory.)
                        ''')
                    inventory.append('Sword')
                else: #3+ time inspecting
                    print('You dig through the armor, but are unable to find anything new.')
            elif userChoice  == 'open':
                if 'Key' not in inventory: #if key has not been picked up
                    print('\nThe chest is locked tight. You\'ll need a key to open it.\n')
                else: #if key is in inventory
                    mathProblem()
                    print('''
        You unlock the chest and find a silver amulet etched with the same runes as the Entrance Hall door.
        The amulet hums softly in your hands.
        (The Silver Amulet is added to your inventory)
                    ''')
                    inventory.append('Silver Amulet') #add to inventory
                    newEntrance = True #new entrance unlocked

            elif userChoice == 'return':
                print('You leave the armory and return to the Entrance Hall.\n')
                entranceRoom()
                return
            else:
                print('\nInvalid option.\n')

def secretPassage(): #passage between entrance room and relic chamber, tests user on more complex math
    global mathLevel
    mathLevel = 4 #updates math level
    print(r'''
    The door behind you slams shut. 
    You know there is no way back upstairs.
          
    A narrow spiral staircase leads downward into darkness.
    The air is damp and heavy.
    Whispers echo along the walls- faint voices of past champions calling out in despair.
    
    At the bottom stands a massive iron door, carved with runes that move before your eyes.
          
    The words form as you approach:
          
    "Only the worthy may touch eternity."

    _|__|__|__|__|__|__|__|__|__|__|__|__|__|__|__|__|__|__|__|__|
    __|__|__|__|__|__|__|__|__|__|__|__|__|__|__|__|__|__|__|__|__
    _|__|__|__|__|__|__|__|__|__|__|__|__|__|__|__|__|__|__|__|__|
    __|__|__|__|__|__|__|__|__|__|__|__|__|__|__|__|__|__|__|__|__
    _|__|__|__|__|__|__|_/            \__|__|__|__|__|__|__|__|__|
    __|__|__|__|__|__|_/                \__|__|__|__|__|__|__|__|_
    _|__|__|__|__|__|_/                  \__|__|__|__|__|__|__|__|
    __|__|__|__|__|__|                   |_|__|__|__|__|__|__|__|_
    _|__|__|__|__|___|                   |__|__|__|__|__|__|__|__|
    __|__|__|__|__|__|              ( )  |_|__|__|__|__|__|__|__|_
    _|__|__|__|__|___|                   |__|__|__|__|__|__|__|__|
    __|__|__|__|__|__|  Only the worthy  |_|__|__|__|__|__|__|__|_
    _|__|__|__|__|___|     may touch     |__|__|__|__|__|__|__|__|
    __|__|__|__|__|__|      eternity     |_|__|__|__|__|__|__|__|_
    _|__|__|__|__|___|                   |__|__|__|__|__|__|__|__|
          


    Choices:
    - OPEN the door
    - LISTEN to the whispers
    ''')

    while True:
        userChoice = input('What would you like to do? OPEN or LISTEN\n')
        if userChoice == 'open': #math problem to entering relic chamber
            mathProblem()
            relicChamber()
        elif userChoice == 'listen':
            print('The whispers form the words: "The Relic judges all who seek to master it."\n')
        else:
            print('\nInvalid option.\n')

def relicChamber(): #user takes the relic and activates the guardian fight
    global mathLevel
    mathLevel = 5
    print(r'''
    A vast circular room stretches before you.
    In the center floats the Relic of Time - a crystalline hourglass, its sands flowing upward.
    The air vibrates with energy.

    ~~~~~~| | |~~~~~~~~| | |~~~~~~~~| | |~~~~~ 
    ~~~~~~| | |~~~~~~~~| | |~~~~~~~~| | |~~~~~
    ~~~~~~| | |~~~~~~~~| | |~~~~~~~~| | |~~~~~
    ~~~~~~| | |~~~~~~~~| | |~~~~~~~~| | |~~~~~
    ~~~~~~| | |~~~~~~~~| | |~~~~~~~~| | |~~~~~
    ~~~~~~| | |~~~~~~+=====+~~~~~~~~| | |~~~~~
    ~~~~~~| | |~~~~~~|(.;.)|~~~~~~~~| | |~~~~~
    ~~~~~~| | |~~~~~~| )Y( |~~~~~~~~| | |~~~~~
    ~~~~~~| | |~~~~~~|(.:.)|~~~~~~~~| | |~~~~~
    ~~~~~~| | |~~~~~~+=====+~~~~~~~~| | |~~~~~
    ~~~~~~| | |~~~~~~~~| | |~~~~~~~~| | |~~~~~
    ~~~~~~| | |~~~~~_________~~~~~~~| | |~~~~~
    ~~~~~~| | |~~~~~|_|_|_|_|~~~~~~~| | |~~~~~
    ~~~~~~| | |~~~~~_|_|_|_|_~~~~~~~| | |~~~~~
    ~~~~~~| | |~~~~~|_|_|_|_|~~~~~~~| | |~~~~~
    ~~~~___________/_|_|_|_|_\__________~~~~~~
    ~~~|_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|_|~~~~~~
            
    Choices:
    - TAKE the Relic
    - WAIT and observe
    ''')
    while True:
        userChoice = input('What would you like to do? TAKE or WAIT\n').lower()
        if userChoice == 'take':
            mathProblem()
            guardianFight() #starts guardian fight
        elif userChoice == 'wait':
            print('You feel the Relic\'s power calling to you, pulling at your thoughts.\n')
        else:
                print('\nInvalid option.\n')

def guardianFight(): #guardian/boss fight
    global mathLevel
    mathLevel = 6 #most difficult math level
    print(r'''
    The moment your fingers touch it, visions flood your mind:
    empires rising and falling, your reflection through countless centuries.
    The tower shakes violently.
    You try to run, but it's already too late.
    
    A terrifying Guardian emerges to defend the treasure. 
    All you can do now is fight your way out.
                                       |\             //
                                        \\           _!_
                                         \\         /___\
                                          \\        [+++]
                                           \\    _ _\^^^/_ _
                                            \\/ (    '-'  ( )
                                           /( \/ | {&}   /\ \
                                             \  / \     / _> )
                                              "`   >:::;-'`""'-.
                                                   /:::/         \
              ___                                 /  /||   {&}   |
            \('.') /                             (  / (\         /
             \)  )/                              / /   \'-.___.-'
              |  |                             _/ /     \ \
             _|  |_                           /___|    /___|      

''')
    #initial health
    playerHP = 25
    guardianHP = 25
    moves = ['attack', 'defend'] #options for guardian and player moves stored as list

    if 'Sword' not in inventory: #penalty for no weapon
       print('You don\'t have a sword to fight with. You lose 5 HP\n') #didn't work for whatever reason
       playerHP-=5 

    while playerHP > 0 and guardianHP > 0: #while either has positive hp, ends when one is 'dead'
        print(f'Champion HP: {playerHP} Enemy HP: {guardianHP}\n')

        playerMove = input('Would you like to ATTACK or DEFEND\n\n').lower()
        if playerMove not in moves: #if not a valid input
            print('Invalid move. Please type ATTACK or DEFEND.\n')
            continue

        guardianRandMove = random.choice(moves)
        guardianAttack = random.randint(1,5)
        playerAttack = random.randint(1,5)
        randDefend = round(random.uniform(0,1),2)
        mathSuccess = mathProblem()

        if not mathSuccess: #penalty for incorrect answer
            guardianRandMove = 'attack'
            playerHP -= guardianAttack

            print(f'''
        Wrong answer! You freeze up and
        the Guardian seizes the opportunity!
        You take a direct hit.
        Player -{guardianAttack} HP
            ''')
            continue
        else:
            if playerMove =='attack' and 'attack' == guardianRandMove:
                #update hp
                playerHP-= guardianAttack
                guardianHP-= playerAttack
                print(f'''
        Both strike fiercely at once!
        Player -{guardianAttack} HP
        Guardian -{playerAttack} HP
                    ''')
            elif playerMove == 'attack' and guardianRandMove == 'defend':
                damage= round(playerAttack - (playerAttack * randDefend),2) #damage = the players attack - (% of attack deflected times the players attack value)
                guardianHP-= damage #update hp
                print(f'''
        You attack aiming to make {playerAttack} damage.
        The Guardian blocks part of your strike
        Guardian -{damage} HP
                    ''')
            elif playerMove == 'defend' and guardianRandMove == 'attack':
                print(f'''
        The Guardian attacks!
        You brace yourself and withstand the blow!
        You fully block it. 
                    ''')
            elif playerMove == 'defend' and 'defend' == guardianRandMove:
                print('''
        Both warriors wait for the other to strike
                    ''')
        guardianHP = round(guardianHP,2) #rounds the hp to 2 places

    if playerHP <= 0:
        print(f'Champion HP: 0 Enemy HP: {guardianHP}\n')
        loseScenario()
    else:
        print(f'Champion HP: {playerHP} Enemy HP: 0\n')
        winScenario()

def winScenario(): #if user wins dialog
    print('''
    You stand above the Guardian, holding the relic in your hands.
    The walls begin to crack. Stones fall from the ceiling.
    Time seems to slow as debris crash all around you.
          
    You leap through the crumbling doorway as the tower implodes behind you.
    Sunlight spills across your face. The Relic glows in your hand.
          
    Outside, silence falls. The ruined tower stands still in the distance.
    The Relic hums softly in your grasp.
    You hear one last whisper:
          
    "Until time calls you again..."''')
    sys.exit()

def loseScenario(): #if user loses dialog
    print('''
    As your strength fades, the Guardian towers over you, 
    its eyes glow with the same light as the Relic of Time.
    The hourglass shatters, its sands swirling into the air like golden smoke.

    Time seems to slow as debris crash all around you.
    The Guardian has blocked your escape and the tower implodes around you.
          
    You have lost.

    [GAME OVER]''')
    sys.exit()

def main():
    try:#when user types ctrl + c to terminate
        welcomeScreen()
        entranceRoom()
    except KeyboardInterrupt: 
        print('\nGame exited. Thank you for playing!\n')

main()

