# Mini School Management System
# ===== TASK 1: Register Students =====

from turtle import update


students = {
    "ST001": {
        "name": "Grace Obi",
        "age": 16,
        "gender": "Female",
        "email": "grace@gmail.com",
        "class": "SS2",
        "subjects": ["Mathematics", "English", "Physics"],
        "scores": {
            "Mathematics": 85,
            "English": 90,
            "Physics": 78
        }
    },
    "ST002": {
        "name": "John Alabi",
        "age": 17,
        "gender": "Male",
        "email": "johnalabi@gmail.com",
        "class": "SS2",
        "subjects": ["Mathematics", "English", "Chemistry"],
        "scores": {
            "Mathematics": 88,
            "English": 82,
            "Chemistry": 95
        }
    },
    "ST003": {
        "name": "Mary Thompson",
        "age": 16,
        "gender": "Female",
        "email": "marythompson@gmail.com",
        "class": "SS2",
        "subjects": ["Mathematics", "English", "Biology"],
        "scores": {
            "Mathematics": 92,
            "English": 87,
            "Biology": 89
        }
    }
}

#print(students)
# Display the name of each student
#print(students["ST001"]["name"])


# Display the email address of a particular student
#print("Grace's email is:", students["ST001"]["email"])



# Retrieve a student's age using the get() method
grace_age = students["ST001"].get("age")
#print("Grace's age is:", grace_age)

#  I added a new student to the dictionary
students["ST004"] = {
    "name": "George Daniella",
    "age": 16,
    "gender": "Male",
    "email": "georgedaniella@gmail.com",
    "class": "SS2",
    "subjects": ["English", "Physics", "Biology"],
    "scores": {
        "English": 79,
        "Physics": 83,
        "Biology": 70
    }
}
#print("students after adding a new student:", students)


# ===== TASK 2: Manage Student Records =====

# 1. Update the age of a student
students["ST001"]["age"] = 17
#print("Grace's new age:", students["ST001"]["age"])

# 2. Changing the email address of a student
students["ST002"]["email"] = "john.alabi@gmail.com"
#print("John's new email:", students["ST002"]["email"])

# 3.I'm adding new field called phone to one student's record
students["ST003"]["phone"] = "07048265034"
#print("Mary's phone number:", students["ST003"]["phone"])

# 4. I'm a new field called state to another student's record
students["ST004"]["state"] = "Lagos"
#print("George's state:", students["ST004"]["state"])

# 5. Now i'm using update() to update two pieces of information for a student
students["ST002"].update({"age": 18, "class": "SS3"})
#print("John's updated record:", students["ST002"])

# 6. Removing a student's phone number using pop()
removed_phone = students["ST003"].pop("phone")
#print("Removed phone number:", removed_phone)
#print("Mary's record after pop():", students["ST003"])

# 7. Also remove one student's gender using del
del students["ST001"]["gender"]
#print("Grace's record after del:", students["ST001"])

# Display the updated student records
#print("Updated student records:", students)

# ===== TASK 3: Manage Academic Records =====

# 1. Adding Chemistry to grace's subjects using append()
students["ST001"]["subjects"].append("Chemistry")

# 2. Add the Chemistry score to grace's scores
students["ST001"]["scores"]["Chemistry"] = 80

#print("Grace's subjects:", students["ST001"]["subjects"])
#print("Grace's scores:", students["ST001"]["scores"])

# 3. Update the Mathematics score of john
students["ST002"]["scores"]["Mathematics"] = 91
#print("John's scores:", students["ST002"]["scores"])

# 4. Removing from a student's subjects list
students["ST003"]["subjects"].remove("Biology")

# 5. Remove the corresponding score from Mary's scores
del students["ST003"]["scores"]["Biology"]

#print("Mary's subjects:", students["ST003"]["subjects"])
#print("Mary's scores:", students["ST003"]["scores"])

# items(): the full report for every student
#print()
print("===== STUDENT REPORTS =====")
for student_id, record in students.items():
    print("-----------------------------")
    print("Student ID:", student_id)
    print("Name:", record["name"])
    print("Age:", record["age"])
    print("Class:", record["class"])
    print("Email:", record["email"])

    #print("Registered subjects:")
    for subject in record["subjects"]:
        #print("   -", subject)
        pass

    print("Scores:")
    for subject, score in record["scores"].items():
        #print("   ", subject, ":", score)
        pass


# ===== TASK 5: Sets (school subjects) =====

school_subjects = {"Mathematics", "English", "Physics", "Chemistry", "Biology"}
print("Original subjects:", school_subjects)

# add(): put ONE new subject into the set
school_subjects.add("Economics")
print("After add():", school_subjects)

# update(): put SEVERAL new subjects in at once
school_subjects.update(["Government", "Literature"])
print("After update():", school_subjects)

#I'm trying to use the remove(): delete a subject that IS in the set
school_subjects.remove("Literature")
print("After remove():", school_subjects) 

# trying to use the discard(): try to delete a subject that is NOT in the set
school_subjects.discard("Agricultural Science")
print("After discard() of a missing subject:", school_subjects)


students["ST002"]["scores"]["Mathematics"] = 91
students["ST002"]["subjects"].append("Biology")
students["ST002"]["scores"]["Biology"] = 84

# ===== TASK 6: Set operations =====
#Mr daniel something worthy of note i do not really understand the set operations so i used ai to generate the code for me and i will try to understand it as i go along 
# ===== TASK 6: Set operations =====

grace_subjects = {"Mathematics", "English", "Physics", "Chemistry"}
john_subjects = {"Mathematics", "English", "Chemistry", "Biology"}

#print("Grace's subjects:", grace_subjects)
#print("John's subjects:", john_subjects)

# intersection(): subjects both students take
common_subjects = grace_subjects.intersection(john_subjects)
print("Subjects both take:", common_subjects)

# union(): all subjects taken by either student
all_subjects = grace_subjects.union(john_subjects)
print("All subjects combined:", all_subjects)

# difference(): subjects Grace takes that John does not
only_grace = grace_subjects.difference(john_subjects)
print("Subjects only Grace takes:", only_grace)

# symmetric_difference(): subjects taken by one of them but not both
taken_by_one_only = grace_subjects.symmetric_difference(john_subjects)
print("Subjects taken by only one of them:", taken_by_one_only)


# ===== TASK 7: Tuples (school information) =====

school_info = ("Greenfield Montessori School", "Lagos", "Secondary", 1995)
print("School information:", school_info)

print("School name:", school_info[0])
print("Location:", school_info[1])
print("Type:", school_info[2])
print("Year established:", school_info[3])

# A tuple is used for school_info because these facts are fixed and should not change while the program runs. 


# ===== TASK 8: School Summary Report =====

print()
print("==============================")
print("      SCHOOL SUMMARY REPORT")
print("==============================")

# School name and location come from the school_info tuple
print("School name:", school_info[0])
print("Location:", school_info[1])

# len() counts the students in the dictionary
print("Total students:", len(students))

#print("Student names:")
for record in students.values():
 print("   -", record["name"])


# Collect every subject taken by any student into a set. Everything here is actually ai goggled mr daniel, like i added earlier i didn't really understand the set operations so i used ai to generate the code for me 
 unique_subjects = set()
for record in students.values():
    for subject in record["subjects"]:
        unique_subjects.add(subject)

print("Number of unique subjects:", len(unique_subjects))
print("Subjects offered:")
for subject in unique_subjects:
    print("   -", subject)  
print()
print("Academic records:")
for student_id, record in students.items():
    print("-----------------------------")
    print("Student ID:", student_id)
    print("Name:", record["name"])
    print("Number of subjects:", len(record["subjects"]))
    for subject, score in record["scores"].items():
        print("   ", subject, ":", score)  