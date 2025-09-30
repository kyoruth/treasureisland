print(r'''
      
                           ___________
                ___________)%{}%%%%%%/
               /{}%%%%%%%%/%%/%%%%%%/
              /%%\% _---_/ \/%%%%%%/
             /%%%%\/    /()|%%%%%%/
            /%%%%%|()  /+ /%%%%%%/
           /%%%%%%%\ +/HH%%\%%%%/
          /%%%%%%/%HH/_/%%%\%%%/
         /%%%%%%/%%\/%%%%%%{}%/
        /%%%%%{}%%%/
       /
      /
     /
    /
   /
      
      
    ''')

print("Welcome to Treasure Island!\n")
print("your mission is to find treasure\n")

choice1 = input("you\'re at crossroad, where do you want to go ? "
                "'left' or 'right' : \n\n").lower()
if choice1 == "left":
    
    choice2 = input(("you\'ve come to a lake. There is an island in the middle of the lake ,"
        "do you want to 'wait' for a boat or you want to 'swim' \n\n").lower())
    
    if choice2 == "wait":
        choice3 = input("you\'ve arrived at the unharmful island,"
                        "There are 3 chests one is 'red',one is 'black',one is 'green' : \n\n")
        if choice3 == "black":
            print("You won buddy..! {'congratulations'}.\n")
        elif choice3 == "red":
            print("you dumbo the red chest is blasted..! {'game over...'}\n")
        elif choice3 == "green":
            print("sorry buddy you the chest is empty..better luck next time\n")
        else:
            print("you choose the chest that did\'nt exist..{'game over'}\n" )
    else:
        print("you're eaten by a shark..({--}), better luck next time.\n")    
    
else:
    print("game over ! {..}\n")
    


