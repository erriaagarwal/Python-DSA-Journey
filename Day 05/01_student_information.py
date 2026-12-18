student_info = {
    "name" : "Ria Agarwal",
    "age" : 24,
    "degree" : "CSE(AI)",
    "graduation year" : 2026,
    "cgpa" : 7.3,
    "city" : "Jaipur"
}
print(student_info)
print(student_info["degree"])
student_info.update({"cgpa" : 8.5})
student_info.update({"target company" : "Google"})
student_info.pop("city")
print(student_info)