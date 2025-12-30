"""
 Challenge: Student Marks Analyzer

Create a Python program that allows a user to input student names along with their marks and then calculates useful statistics.

Your program should:
1. Let the user input multiple students with their marks (name + integer score).
2. After input is complete, display:
   - Average marks
   - Highest marks and student(s) who scored it
   - Lowest marks and student(s) who scored it
   - Total number of students

Bonus:
- Allow the user to enter all data first, then view the report
- Format output clearly in a report-style layout
- Prevent duplicate student names
"""

class Student:
    def __init__(self, name: str, marks: float):
        self.name = name
        self.marks = marks


class StudentCollector:
    def __init__(self):
        self.students = []

    def collect_marks(self):
        while True:
            name = input("Enter the student name (or 'done'): ").strip()
            if name.lower() == "done":
                break

            if any(s.name == name for s in self.students):
                print("Student already exists")
                continue

            try:
                marks = float(input(f"Enter marks for {name}: "))
                self.students.append(Student(name, marks))
            except ValueError:
                print("Please enter a valid number for marks")

    def display_report(self):
        if not self.students:
            print("No student data")
            return

        marks_list = [s.marks for s in self.students]

        max_score = max(marks_list)
        min_score = min(marks_list)
        avg_score = sum(marks_list) / len(marks_list)

        toppers = [s.name for s in self.students if s.marks == max_score]
        bottomers = [s.name for s in self.students if s.marks == min_score]

        print(f"Topper(s): {toppers} with {max_score}")
        print(f"Lowest scorer(s): {bottomers} with {min_score}")
        print(f"Average score: {avg_score:.2f}")

        print("\nDetailed Marks:")
        for s in self.students:
            print(f"- {s.name}: {s.marks}")


def main():
    collector = StudentCollector()
    collector.collect_marks()
    collector.display_report()

if __name__ == "__main__":
    main()
    