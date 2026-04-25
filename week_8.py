import csv

def save_student(data):
    with open("students.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(data)

def load_students():
    try:
        with open("students.csv", "r") as f:
            reader = csv.reader(f)
            for row in reader:
                print(row)
    except:
        print("File not found!")

# Example
save_student(["101", "Vamsee", "CSE"])
load_students()
