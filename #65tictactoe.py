#65TicTacToe
grid={1:" ",2:" ",3:" ", 4:" ", 5:" ",6:" ",7:" ",8:" ",9:" "}

def show():
    print()
    print("-"*13)
    print("| "+grid[1]+" | "+grid[2]+" | "+grid[5]+" |")

    
    print("-"*13)
    print("| "+grid[4]+" | "+grid[5]+" | "+grid[6]+" |")
    
    print("-"*13)
    print("| "+grid[7]+" | "+grid[8]+" | "+grid[9]+" |")

    print("-"*13)
    print()

p1=input("Enter player 1's name:")
p2=input("Enter player 2's name:")

turn=1

while True:
    show()
    if turn %2==1:
        pos = int(input(p1+"Enter the position to place X:"))

        if pos in grid and grid[pos]==" ":
            grid[pos]="X"
            

    else:
        pos=int(input(p2+"Enter the position to place O:"))
        if pos in grid and grid[pos]==" ":
            grid[pos]="O"

    


    
    turn+=1

    if grid[1]==grid[2]==grid[3] and grid[1]!=" ":
        if grid[1]=="X":
            print(p1,"wins")
            
        else:
            print(p2,"wins")
        show()
        break
    if grid[4]==grid[5]==grid[6] and grid[4]!=" ":
        if grid[4]=="X":
            print(p1,"wins")
            
        else:
            print(p2,"wins")
        show()
        break
    if grid[7]==grid[8]==grid[9] and grid[7]!=" ":
        if grid[7]=="X":
            print(p1,"wins")
            
        else:
            print(p2,"wins")
        show()
        break
        
            




    
