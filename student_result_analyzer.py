marks = [85, 92, 78, 96, 88]
Total_Students = len(marks)
Highest_Marks = max(marks)
Lowest_Marks = min(marks)
Average_marks = round(sum(marks)/len(marks),2)
Students_passed = 0
Students_Failed = 0
for i in marks:
    if i>=50:
        Students_passed += 1
    else:
        Students_Failed += 1
print("----- Student Result Summary -----")
print("Total Students: ", Total_Students)
print("Highest Marks: ", Highest_Marks)
print("Lowest Marks: ", Lowest_Marks)
print("Average Marks: ", Average_marks)
print("passed Students:",Students_passed )
print("failed Students:", Students_Failed)
print("---------------------------------")
