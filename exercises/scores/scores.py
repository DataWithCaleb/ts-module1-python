

import csv
import statistics

with open("scores.csv") as file:
    reader = csv.DictReader(file)


    scores=[]
    students = []

    for row in reader:
        students.append(row)
        scores.append(int(row["score"]))

    mean = statistics.mean(scores)
    median = statistics.median(scores)

    top = max(students,key= lambda students: int(students["score"]))
    bottom = min(students, key = lambda students: int(students["score"]))


    print("Mean is: ", mean)
    print("Median is:", median)
    print("Top student is:",top["name"])
    print("Bottom student is:", bottom["name"])