print("Hello! I am AI bot , What's your name:")

name=input("Enter Your name:")

print("Nice to meet you {name}")

print("how are feeling today {name} (good/bad)")

mood=input().lower()
if mood=="good":
    print("I'm glad to hear that")
elif mood=="bad":
    print("I'm sorry to hear that. hope u get better soon:)")
else:
    print("I see sometimes its hard to put feelings into words")

print(f"it was nice chatting with you {name} Good byee")