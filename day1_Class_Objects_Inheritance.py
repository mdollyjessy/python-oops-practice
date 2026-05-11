#Learning OOPs Concept
class Student:
    def __init__(self, name, grade, marks):
        self.name = name
        self.grade = grade
        self.marks = marks
    
    def __str__(self):
        return f"Student: {self.name} | Grade: {self.grade} | Marks: {self.marks}"
    
    def get_report(self):
        if self.marks >= 90:
            return f"{self.name} scored {self.marks} - Excellent!"
        elif self.marks >= 70:
            return f"{self.name} scored {self.marks} - Well done!"
        else:
            return f"{self.name} scored {self.marks} - Needs improvemnent"

    def get_promote(self):
        if self.marks >= 50:
            self.grade = self.grade + 1
            return f"{self.name} got promoted to grade {self.grade}"
        else:
            return f"{self.name} need to repeat grade {self.grade}"
        
    def add_marks(self, extra_marks):
        old_marks = self.marks
        self.marks += extra_marks
        return f"{self.name}'s marks got updated from {old_marks} to {self.marks}"

class ScratchStudent(Student):
    def __init__(self, name, grade, marks, scratch_project):
        super().__init__(name, grade, marks)
        self.scratch_project = scratch_project
    def show_project(self):
        return f"{self.name}'s project: {self.scratch_project}"
    
    def get_report(self):
        return f"{self.name} scored {self.marks} and created a Scratch project: {self.scratch_project} - Great work!"
    
class PythonStudent(Student):
    def __init__(self, name, grade, marks, python_project):
        super().__init__(name, grade, marks)
        self.python_project = python_project

    def show_project(self):
        return f"{self.name}'s Python project: {self.python_project}"
    
S1 = ScratchStudent('Aarush', 4, 78, "Moving Cat")
S2 = PythonStudent('Priyanshi', 5, 89, "Calculator")

print(S1.get_report())
print(S2.get_report())