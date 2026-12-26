
cards = {} 
filename = input("Which question file? (e.g. questions.txt) ")
with open(filename) as file:
    for line in file:
        result = line.strip().split(",")
        if len(result) == 2:
            cards[result[0]] = result[1]    # result[0] is the question and result[1] is the answer
score = 0  # before the loop     
missed = {}  # the idea is to collect wrong answers, then retry until correct or out of tries.  
for question, answer in cards.items():
    a = input(question + " ").strip()
    if a.lower() == answer.lower():
        print("Correct!")
        score = score + 1
    else:
        print("Not quite!")
        missed[question] = answer
print("You got " + str(score) + " out of "+str(len(cards)))
tries = 1  # the first round counts as one try
while missed and tries< 3:
    print("Let's retry the ones you missed.")
    still_missed = {}
    for question,answer in missed.items():
        b = input(question + " ").strip()
        if b.lower() == answer.lower():
            print("Correct!")
        else:
            print("Not quite!")
            still_missed[question] = answer
    missed = still_missed
    tries = tries + 1
    
for question, answer in missed.items():
    print("The answer is "+ answer)