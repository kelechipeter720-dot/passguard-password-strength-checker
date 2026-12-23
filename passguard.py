import getpass
name= input ("enter your name ")
while True:
    password=getpass.getpass ("enter your password ")
    password_strenth=0
    if len(password) <10:
        
        print ("password too short")
    else:
        print("password lenght is okay")
        
        password_strenth+=1
        has_number=False
        has_capital=False
        has_special=False 
        for ch in password:
            if ch.isdigit():
                has_number= True
            if ch.isupper():
                has_capital= True
            if ch in "@!$%":
                has_special=True
        if has_number:
            print ("has number")
            password_strenth+=1
        else:
            print ("no number")
        if has_capital:
            print("has capital")
            password_strenth+=1
        else:
            print ("no capital")
        if has_special:
            print("has specials")
            password_strenth+=1
        else:
            print ("no specials")  
        print ("suggestion")

        if not has_number:
            print ("add a number.")

        if not has_capital:
            print ("add an uppercase letter")
        if not has_special :
            print ("add a sppecial character.eg @")   

        print ("password_strenth", password_strenth)    
        if password_strenth <2:
            print ("password is weak")
        elif password_strenth < 3:
            print ("medium")
        elif password_strenth ==4:
            print ("Passwprd is stronng")      
            break


