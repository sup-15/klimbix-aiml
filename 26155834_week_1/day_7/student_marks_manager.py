class MarksManager:

    def __init__(self):
        self.records = {}

    # Add student
    def add_student(self, name, marks):
        self.records[name] = marks
        print("Student added successfully!")

    # Calculate average
    def average(self, name):
        marks = self.records[name]
        return sum(marks) / len(marks)

    # Find topper
    def topper(self):
        if not self.records:
            return None

        top_name = max(self.records, key=self.average)
        return top_name

    # Save records to file
    def save(self, filename="marks.txt"):
        with open(filename, "w") as file:
            for name, marks in self.records.items():
                avg = self.average(name)
                file.write(f"{name}: {marks}, Average: {avg:.2f}\n")

        print("Records saved successfully!")

manager = MarksManager()

while True:
    print("\n===== STUDENT MARKS MANAGER =====")
    print("1. Add Student")
    print("2. Show Average")
    print("3. Show Topper")
    print("4. Save Records")
    print("5. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            name = input("Enter student name: ")

            if name in manager.records:
                print("Student already exists!")
                continue

            marks = []
            n = int(input("Enter number of subjects: "))

            if n <= 0:
                print("Enter at least one subject!")
                continue

            for i in range(n):
                mark = float(input(f"Enter marks for subject {i+1}: "))

                if mark < 0 or mark > 100:
                    raise ValueError("Marks must be between 0 and 100.")

                marks.append(mark)

            manager.add_student(name, marks)

        elif choice == 2:
            name = input("Enter student name: ")

            if name in manager.records:
                print("Average:", manager.average(name))
            else:
                print("Student not found!")

        elif choice == 3:
            name = manager.topper()

            if name is None:
                print("No student records available!")
            else:
                print("Topper:", name)
                print("Average:", manager.average(name))

        elif choice == 4:
            manager.save()

        elif choice == 5:
            print("Thank you! Program ended.")
            break

        else:
            print("Invalid choice! Try again.")

    except ValueError as e:
        print("Invalid input:", e)

    except ZeroDivisionError:
        print("Cannot calculate average!")
