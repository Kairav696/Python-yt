score = 0

print("Welcome to the quiz Game")

answer = input("what is the capital of INDIA")

if answer.lower() == "new delhi":
    print("CORRECT")
    score += 1
else:
    print("WRONG")
    
answer = input("Which language is used for web development? ")

if answer.lower() == "javascript":
    print("CORRECT")
    score += 1
else:
    print("WRONG")
    
print("Ypur final score is:", score)