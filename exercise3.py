print("User's Registration System")

try:
    name = input("ENTER USERNAME: ")
    
    if name == "":
        print("PLEASE ENTER A USERNAME")
    
    else:
        age = int(input("ENTER AGE: "))

        if age <= 0:
            print("AGE IS INVALID")

        else:
            file = open("users.txt","a")
            file.write(name + " - " + str(age) + "\n")
            file.close()

            print("SUCCESSFULLY SAVED")

except ValueError:
    print("Error: ONLY NUMBER TO BE INPUTED")

except:
    print("SOMETHING WENT WRONG, PLEASE TRY AGAIN")

finally:
    print("\nSAVED USERS")

    try:
        file = open("users.txt","r")

        for x in file:
            print(x.strip())

        file.close()

    except:
        print("USERS HAS  NOT BEEN SAVE")

    print("THE SYSTEM HAD BEEN COMPLETED")