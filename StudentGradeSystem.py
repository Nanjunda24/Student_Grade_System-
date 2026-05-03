
class Student:
    def invoke(self):
        print("----------Student Grade Sysytem---------------")
        num_of_subject = int(input("Enter the number of subject: "))

        marks = [] 

        total_marks = 0  

        for i in range (0,num_of_subject,1):
            mark = int(input(f"Enter the marks of Subjcet {i+1} : "))
            if mark >= 0 and mark <=100:
                marks.append(mark)
                total_marks = total_marks + mark
            else:
                print("Marks must be between 1 - 100!!!!")


        average_marks =  total_marks / num_of_subject

        if average_marks >= 90 and average_marks <= 100:
            grade = "A+"
        elif average_marks >= 80 and average_marks < 90:
            grade = "A"
        elif average_marks >= 65 and average_marks  < 80 :
            grade = "B+"
        elif average_marks >= 45 and average_marks  <65:
            grade = "B"
        elif average_marks >= 35 and average_marks < 45 :
            grade = "C+"

        elif average_marks < 35 :
            grade = "Fail"

        else:
            print("Invalid  choice !!!!")

        print("-------Results--------")
        print(f"Total marks        :{total_marks} / {num_of_subject*100} ")
        print("Average marks       : ",average_marks)
        print(f"Average percentage :{total_marks/num_of_subject} ")  
        print("Grade               : ", grade) 

        for mark in marks:
            print(mark)


s = Student()

s.invoke()


    
