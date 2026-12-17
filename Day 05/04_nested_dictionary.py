student_record = {
    "Student_1":{
     "Name" : input("Enter Student Name: "),
     "Subjects" : {
         "Math" : float(input("Enter Math Marks: ")),
         "Science" : float(input("Enter Science Marks: ")),
         "English" : float(input("Enter English Marks: "))
     }
    },
    "Student_2" :{
      "Name" : input("Enter Student Name: "),
      "Subjects" : {
            "Math" : float(input("Enter Math Marks: ")),
            "Science" : float(input("Enter Science Marks: ")),
            "English" : float(input("Enter English Marks: "))
           }
          }  
    }
print(student_record)
print(student_record["Student_1"]["Subjects"]["Science"])
print(student_record["Student_2"]["Subjects"]["English"])
student_record["Student_1"]["Subjects"].update({"Math" : 98})
student_record["Student_1"]["Subjects"].update({"Computer Science" : 89})
student_record["Student_2"]["Subjects"].update({"Computer Science" : 98})
print(student_record)
total_marks = sum(student_record["Student_1"]["Subjects"].values())
average_marks = total_marks / len(student_record["Student_1"]["Subjects"])
print(average_marks)