#import the tools needed from gradebook
import csv
import statistics


# convert the student scores to grade
def letter(score):
    if score >= 90 :
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"
    #this function reads student records from the csv file
def read_students(filename):
    students = []
        #open the csv file
    with open(filename, newline="") as file:
        reader = csv.DictReader(file) 
        for row in reader:
                #convert the score into number 
            try:           
                 score = int(row[ "score" ])
                 row[ "score" ] = score
                 row["grade"] = letter(score)
                 students.append(row)       
            except ValueError:
                print(f"skipping {row['name']}:{row['score']}")
    return students
#This calculates the class statistics
def class_statistics(students):
     scores=[student["score"] for student in students]
     count=len(scores)
     mean=statistics.mean(scores)if scores else 0
     median=statistics.median(scores) if scores else 0
     return count,mean,median
def find_extremes(students):
     highest=max(students, key=lambda student:student["score"])
     lowest=min(students, key=lambda student:student["score"])
     return highest, lowest

#sort student from highest to lowest
def sort_students(students):
     return sorted(students, key=lambda student:student["score"], reverse=True)

#write gradebook results
def write_reports(students,filename):
    with open(filename,"w") as file:
        file.write("gradebook Report\n")
        file.write("=====================\n")
        file.write(f"Total students:{len(students)}\n")
        scores=[student["score"] for student in students]
        if scores:
            file.write(f"Average score: {statistics.mean(scores):.2f}\n")
            file.write(f"Median score:{statistics.median(scores):.2f}\n")
        file.write("\nstudent Result:\n")
        for student in students:
            file.write(f"{student['name']} - {student['score']} - {student['grade']}\n")
def main():
     students=read_students("students.csv")
     count,mean,median=class_statistics(students)
     highest,lowest=find_extremes(students)
     sorted_students=sort_students(students)
     write_reports(sorted_students,"report.txt")
     print("gradebook report created successfully!")
if __name__ =="__main__":
     main()

               


