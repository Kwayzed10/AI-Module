print("Hello Im An AI Bot. Whats Your Name? : ")
name = input()
print(f"Nice To Meet You, {name}!")
print("How Are You Feeling Today? (good/bad) : ")
mood = input().lower()
if mood == "good":
    print("Im Glad To Hear That . :) ")
elif mood == "bad":
    print("Im Sorry to Hear That. Can I Help?")
else:
    print("I See. Somtimes Its Difficult To Put It Words")
print(f"It Was nice Chatting With You {name}!","Goodbye!")