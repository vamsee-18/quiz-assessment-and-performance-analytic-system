# Stage 3: Question Bank

questions = ["2+2?", "Capital of India?"]
answers = ["4", "Delhi"]

for i in range(len(questions)):
    user_ans = input(questions[i] + " ")
    if user_ans == answers[i]:
        print("Correct!")
    else:
        print("Wrong!")
