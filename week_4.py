# Stage 4: Functions

questions = ["2+2?", "Capital of India?"]
answers = ["4", "Delhi"]

def display_questions():
    for q in questions:
        print(q)

def accept_answers():
    user_answers = []
    for q in questions:
        ans = input(q + " ")
        user_answers.append(ans)
    return user_answers

def evaluate_quiz(user_answers):
    score = 0
    for i in range(len(answers)):
        if user_answers[i] == answers[i]:
            score += 1
    return score

ua = accept_answers()
print("Score:", evaluate_quiz(ua))
