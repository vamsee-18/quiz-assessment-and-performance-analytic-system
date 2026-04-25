def validate_score(score):
    try:
        score = int(score)
        if score < 0:
            raise ValueError("Score cannot be negative")
        return score
    except:
        print("Invalid score!")
        return None

# Example
s = validate_score(input("Enter score: "))
print(s)
