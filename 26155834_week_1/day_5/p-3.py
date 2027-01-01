class Student:
    def __init__(self, name, skill):
        self.name = name
        self.skill = skill

s1 = Student("Rahul", "Python")
s2 = Student("Priya", "Java")
s3 = Student("Aman", "C++")

students = [s1, s2, s3]

for s in students:
    print("Name:", s.name)
    print("Skill:", s.skill)
