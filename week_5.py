# Stage 5: Collections

results = {}
students = set()
attempts = []

student_id = input("Enter ID: ")
score = int(input("Enter Score: "))

students.add(student_id)
results[student_id] = score
attempts.append((student_id, score))

print("Results:", results)
print("Unique Students:", students)
print("Attempts:", attempts)
