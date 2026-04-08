def add(n1,n2):
    return n1 + n2

def subtract (n1,n2):
    return n1 - n2

def user_data():
    num1 = int(input("Enter 1st number : "))
    num2 = int(input("Enter 2nd number : "))
    return num1,num2

def main():
    print ("Welcome to simple calculator")
    while True :
        print("1 for addition , 2 for subtraction , 3 for exist")
        choice = int(input("Enter 1 or 2 or 3 : "))

        if choice == 1 :
            n1,n2  = user_data()
            print ("The sum is",n1 + n2)
        elif choice == 2:
            n1,n2 = user_data()
            print("The subtraction is",n1-n2)

        elif choice == 3:
            print("""
                   Thank you 
                    See ya!
                    """)
            break
        else:
            print("Invalid number")

main()
            



    