print("\nWelcome\n to this leapyear detecting machine.\n" \
"PLEASE TYPE A VALID YEAR TO GET RESULT✔️.\n ")
while  True:
    i = str(input("enter r to resume✅ and e to exit❌.\n"))
    if i == "e":
        break
    elif i == "r":
        Y = int(input("Type a year : "  ))
        a = Y % 100
        if a == 0:
            b = Y%400
            if b == 0:
                print('This is a leapyear✅\n')
            else:
                print('this is not a leapyear❌\n')
        else:
            c = Y%4
            if c == 0:
                print('This is a leapyear✅\n')
            else:
                print('this is not a leapyear❌\n')
    else:
        print("type a valid key\n")                   
print('\nthank you for using my tool😀')
input('press enter to exit')