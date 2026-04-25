# WEEK 10 - Single File (Simulating Package Structure)

# ---------- student package ----------
class Student:
    def __init__(self, sid, name, dept):
        self.sid = sid
        self.name = name
        self.dept = dept

    def display(self):
        print(f"[Student] ID: {self.sid}, Name: {self.name}, Dept: {self.dept}")


# ---------- quiz package ----------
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


# ---------- result package ----------
class Result:
    def __init__(self):
        self.results = {}

    def add_result(self, sid, score):
        self.results[sid] = score

    def display_results(self):
        print("\n--- Results ---")
        for sid, score in self.results.items():
            print(f"Student {sid}: {score}")


# ---------- analytics package ----------
def show_average(results):
    if len(results) == 0:
        print("No data available")
        return

    avg = sum(results.values()) / len(results)
    print("[Analytics] Average Score:", avg)


# ---------- Main (clean usage like package) ----------
def main():
    res = Result()
    quiz = Quiz()

    while True:
        print("\n1. Register Student")
        print("2. Take Quiz")
        print("3. Show Results")
        print("4. Analytics")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            sid = input("Enter ID: ")
            name = input("Enter Name: ")
            dept = input("Enter Dept: ")
            student = Student(sid, name, dept)
            student.display()

        elif choice == "2":
            sid = input("Enter Student ID: ")
            score = quiz.conduct_quiz()
            res.add_result(sid, score)

        elif choice == "3":
            res.display_results()

        elif choice == "4":
            show_average(res.results)

        elif choice == "5":
            print("Exiting...")
            break

        else:
            print("Invalid choice!")


# Entry point
if __name__ == "__main__":
    main()
