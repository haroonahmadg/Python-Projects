def cards_games():
    import random as rd
    print("Rock,Paper,Scissor.")
    user=input("pick a card: ")
    computer=rd.choice(["rock","paper","scissor"])
    print("computer card:",(computer))
    if computer==user:
        print("Tie.")
    elif computer=="rock"  and  user=="paper" or   computer=="paper"   and  user=="scissor" :
        print("You wins")
    elif computer=="paper"  and  user=="rock" or   computer=="scissor" and user=="paper" :
        print("computer wins")
    elif computer=="rock" and  user=="scissor" or  computer=="scissor" and user=="paper":
        print("computer win")
    elif computer=="scissor" and user=="rock":
        print("you wins")
    else:
        print("")

while True:
    print("1.Play Again.")
    print("2.Exit.")
    choice=input("input (1-2) Option.")
    if choice=="1":
        cards_games()
    elif choice=="2":
        print("exiting .... Goodbye")
        break
    else:
        print("Invalid Opreater")