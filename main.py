
# for i in range(10):
#     print("hello world")


# fruit='banana'

# for i in fruit:
#     print(i)


# txt = "The best things, in life are free!"
# text2=txt.split(",")
# print("free" in txt)
# print(text2)


# theList="mangoo"

# print(theList[1:])



name=[]
mathMarks=[]
scienceMarks=[]
computerMarks=[]
averageMarks=[]



for i in range(3):
    studentName=input(f"Enter Name of student {i+1}\t")
    name.append(studentName)
    studentMathMarks=int(input(f"Enter {name[i]} mathMarks\t"))
    mathMarks.append(studentMathMarks)
    studentscienceMarks=int(input(f"Enter {name[i]} scienceMarks\t"))
    scienceMarks.append(studentscienceMarks)
    studentcomputerMarks=int(input(f"Enter {name[i]} computerMarks\t"))
    computerMarks.append(studentcomputerMarks)
    studentAverage=(mathMarks[i]+scienceMarks[i]+computerMarks[i])/3
    averageMarks.append(studentAverage)

    
   
    



for i in range(len(name)):
    print(name[i])
    print(f"Math Marks {name[i]}: {mathMarks[i]}")
    print(f"Science Marks {name[i]}: {scienceMarks[i]}")
    print(f"Computer Marks {name[i]}: {computerMarks[i]}")
    print(f"Average of {name[i]}: {averageMarks[i]}")


