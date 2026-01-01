import data
import random

def get_random_data():
    random_data = data.data_list[random.randrange(len(data.data_list))]
    return random_data["name"], random_data["followers"]

def check(c, a, b):
    if(c == "a"):
        if a > b:
            return 1
        else:
            return 0
    elif(c == "b"):
        if b > a:
            return 1
        else:
            return 0
    else:
        msg = "Invalid input"
        return msg

def game(r=0, n="", f="", s=0, msg=""):
    score = s
    print(f"\nYour score: {score}")
    if(r == 1):
        a_name, a_followers = n, f
        b_name, b_followers = get_random_data()
    else:    
        a_name, a_followers = get_random_data()
        b_name, b_followers = get_random_data()
        
    print(f"A. {a_name}")
    print("vs")
    print(f"B. {b_name}")
    print(msg)
    choice = input("Choose A or B: ").lower()
    check_choice = check(choice, a_followers, b_followers)
    
    if(check_choice == 1):
        score += 1
        r = 1
        return game(r, b_name, b_followers, score)
    elif(check_choice == 0):
        return score
    
print("Who has more followers?")    
score = game()
print(f"Your final score is: {score}")
