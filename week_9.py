# WEEK 9 - Single File Version (Simulating Modules)

# ---------- Student Module ----------
class Student:
    def __init__(self, sid, name, dept):
        self.sid = sid
        self.name = name
        self.dept = dept

    def display(self):
        print(f"ID: {self.sid}, Name: {self.name}, Dept: {self.dept}")


# ---------- Quiz Module ----------
class Quiz:
    def __init__(self):
        self.questions = ["2+2?", "Capital of India?"]
        self.answers = ["4", "Delhi"]

    def conduct_quiz(self):
        score = 0
        for i in range(len(self.questions)):
            ans = input(self.questions[i] + " ")
            if ans == self.answers[i]:
                score += 1
        return score


# ---------- Result Module ----------
class Result:
    def __init__(self):
        self.results = {}

    def add_result(self, sid, score):
        self.results[sid] = score

    def display_results(self):
        print("\n--- Results ---")
        for sid, score in self.results.items():
            print(f"Student {sid}: {score}")


# ---------- Analytics Module ----------
def show_average(results):
    if len(results) == 0:
        print("No data available")
        return

    avg = sum(results.values()) / len(results)
    print("Average Score:", avg)


# ---------- Main Program ----------
res = Res
