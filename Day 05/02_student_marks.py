marks = {}

marks.update({
    "Math": float(input("Enter Math marks: ")),
    "Science": float(input("Enter Science marks: ")),
    "English": float(input("Enter English marks: "))
})

total_marks = sum(marks.values())
average_marks = total_marks / len(marks)
highest_marks = max(marks.values())
lowest_marks = min(marks.values())

print(f"Marks: {marks}")
print(f"Subjects: {list(marks.keys())}")
print(f"All marks: {list(marks.values())}")
print(f"Total marks: {total_marks}")
print(f"Average marks: {average_marks:.2f}")
print(f"Highest marks: {highest_marks}")
print(f"Lowest marks: {lowest_marks}")