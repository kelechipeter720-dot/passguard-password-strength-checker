import requests
import hashlib
import getpass
import math
from pathlib import Path

def check_pwned_password(password):
    hashed_password = hashlib.sha1(password.encode()).hexdigest().upper()

    prefix = hashed_password[:5]
    suffix = hashed_password[5:]

    url = f"https://api.pwnedpasswords.com/range/{prefix}"

    try:
        response = requests.get(
            url,
            headers={
                "User-Agent": "PassGuard-Password-Checker",
                "Add-Padding": "true"
            },
            timeout=5
        )

        response.raise_for_status()

        for line in response.text.splitlines():
            hash_suffix, count = line.split(":")

            if hash_suffix == suffix:
                return int(count)

        return 0

    except requests.exceptions.Timeout:
        print("Breach check unavailable: request timed out.")
        return None

    except requests.exceptions.ConnectionError:
        print("Breach check unavailable: no internet connection.")
        return None

    except requests.exceptions.RequestException:
        print("Breach check unavailable: network error.")
        return None
def estimate_entropy(password):

    length= len(password)
    pool_size=0
    if any (ch.islower() for ch in password):
        pool_size += 26

    if any(ch.isupper() for ch in password):
        pool_size += 26

    if any (ch.isdigit() for ch in password):
        pool_size += 10

    if any (not ch.isalnum() for ch in password):
        pool_size += 32
    if pool_size ==0:
        return 0
    entropy= length * math.log2(pool_size)   
    return entropy 
def check_common_password(password):
    password = password.lower()
    common_file =Path(__file__).with_name("common.txt")
    with open (common_file, "r") as file:
        common_word = file.read().splitlines()

    for word in common_word:
        if word in password:
            return True
    return False
      
def check_keyboard_sequence(password):
    sequences= ["qwerty", "asdf", "1234", "abcd"]      
    password = password.lower()

    for sequence in sequences:
        if sequence in password:
            return True
    return False
def check_repeated_characters(password):
    for i in range(len(password) -3):
        if password[i] == password[i+1] == password[i+2] == password[i+3]:
            return True
    return False   
def check_year_pattern(password):
    for year in range (1900,2100):
        if str(year) in password:
            return True
    return False     
if __name__ == "__main__":
    print ("Welcome to PassGuard")
    while True:
        password=getpass.getpass ("enter your password ")
        risk_score=0
        breach_count = check_pwned_password(password)

        if breach_count is None:
            print("Breach check unavailable.")
        elif breach_count > 0:
            print(f"Warning: This password appeared in {breach_count} data breaches!")
            risk_score += 1
        else:
            print("No breach detected.")
        is_common =check_common_password(password)
        if is_common:
            print("warning: your password contains a common word.")
            risk_score +=1
        else:
            print ("No common password detected.")
        has_sequence = check_keyboard_sequence(password)  
        if has_sequence:
            print("Warning: your password contains a keyboard or number sequence.")
            risk_score +=1
        else:
            print("No keyboard sequence detected.")
        has_repeated= check_repeated_characters(password)
        if has_repeated:
            print ("warning: your password contains repeated chcracters.")    
            risk_score +=1
        else:
            print ("No repated characters detected.")
        has_year= check_year_pattern(password)
        if has_year:
            print("Warning: your password contains a year.")
            risk_score +=1
        else:
            print ("No year pattern detected.")
        entropy= estimate_entropy(password)
        print (f"Estimated entropy: {entropy:.2f}bits")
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
                print ("no special")  
            print ("suggestion")

            if not has_number:
                print ("add a number.")

            if not has_capital:
                print ("add an uppercase letter")
            if not has_special :
                print ("add a special character.eg @")   

            password_strenth -=risk_score 
            password_strenth= max(password_strenth,0)

            print ("password_strenth", password_strenth)  
            if password_strenth <2:
                print ("password is weak")
            elif password_strenth <=3:
                print ("medium")
            elif password_strenth ==4:
                print ("Password is strong")      
                break

