student_info = {
    "name" : "Ria Agarwal",
    "Age" : 24,
    "Degree" : "CSE(AI)",
    "Graduation Year" : 2026,
    "CGPA" : 7.3,
    "City" : "Jaipur"
}
print(student_info)
print(student_info["Degree"])
student_info.update({"CGPA" : 8.5})
student_info.update({"target company" : "Google"})
student_info.pop("City")
print(student_info)