#Part A
#Student Learning Tracker
student = [ {
    "Name":"Alok",
    "Age":"33",
    "City":"Delhi",
    "Courses": ["Math", "Python", "AI"],
    "Batch": ("1994", "BatchA"),
    "Completed_skills": {"C#", "Sql","React", "Driving", "Swimming", "C#"}
  },
  {
    "Name":"Roopa",
    "Age":"29",
    "City":"Jaunpur",
    "Courses": ["Sociology", "History", "Geo"],
    "Batch": ("1994", "BatchA"),
    "Completed_skills": {"C#", "Sql","React", "Driving", "Swimming", "C#"}
  },
  {
    "Name":"Varsha",
    "Age":"26",
    "City":"Noida",
    "Courses": ["Economic", "Python", "English"],
    "Batch": ("1994", "BatchA"),
    "Completed_skills": {"C#", "Sql","React", "Driving", "Swimming", "C#"}
  }
]


#Part B
#1. Print the student’s name and city using dictionary keys.
print("1. Output")
for item in student:
  for key, value in item.items():
    name = ""
    city = ""
    if key == "Name" :
      name = value
      print(f"Name : {name}", end = " ")
    elif key == "City":
      city = value
      print(f"City : {city}", end = " ")
    else:
      pass
  print()

#2. Print the first course and the last course using list indexes.
print("2. Output")
for item in student:
  studentName = ""
  FirstAndLastCourses = ""
  for key, value in item.items():
    if key == "Name":
      studentName = value
    elif key == "Courses":
      FirstAndLastCourses = value[0] + " ," + value[len(value)-1]
    else:
      pass
  print(f"{studentName}'s first and last Courses are : {FirstAndLastCourses}")

  #3. Add one new course to the end of the course list using `append()`.
print("3. Output")
for item in student:
  for key, val in item.items():
    if key == "Courses":
      val.append("GenAI")
      print(f"{item["Name"]}'s updated {key} are : {val}")

  #4. Change the second course to a new title using an index assignment.
print("4. Output")
for item in student:
  for key, val in item.items():
    if key == "Courses":
      val[1] = "DSA"
      print(f"{item["Name"]}'s updated {key} are : {val}")

#5. Add a new skill to `completed_skills` using `add()`.
print("5. Output")
for item in student:
  for key, val in item.items():
    if key == "Completed_skills":
      val.add("Python")
      print(f"{item["Name"]}'s updated {key} are : {val}")

#6. Print the number of unique completed skills using `len()`.
print("6. Output")
for item in student:
  for key, val in item.items():
    if key == "Completed_skills":
       print(f"{item["Name"]}'s updated skills are : {len(item[key])}")

#7 Add a new dictionary key called `learning_goal` with a short description.
print("7. Output")
for item in student:
  item["learning_goal"] = "Complete Python and LLM course with best quality."
  print(item)

#8 Print a readable summary using `print()` or f-strings. Include the student name, updated courses, batch, skills and goal.
print("8. Output")
for s in student:
  for k,v in s.items():
    if k == "Name":
      print(f"Hi my name is : {v}.")
    if k == "Age":
      print(f"I am {v} year old.")
    if k == "City":
      print(f"I live in {v} city.")
    if k == "Courses":
      print(f"I have opted these {v} courses.")
    if k == "Batch":
      print(f"I have been assigned to {v} batch.")
    if k == "Completed_skills":
      print(f"I have already completed {v} skilss.")
    if k == "learning_goal":
      print(f"My learning goal of the year is \"{v}\"")
  print()

# Part C

# Use an if/else statement to check whether the skill "Python Basics" exists in completed_skills.
# Print one of these messages:
#Python Basics has been completed.
# OR
#Python Basics is not completed yet.

for s in student:
  for k,v in s.items():
    if k == "Completed_skills":
      if "Python Basics" in v or "Python" in v:
        print(f"{s["Name"]}, Python Basics has been completed.")
      else:
        print(f"{s["Name"]}, Python Basics is not completed yet.")
