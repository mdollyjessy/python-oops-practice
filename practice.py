class Student:
    def __init__(self, name, grade, marks):
        self.name = name
        self.grade= grade
        self.marks = marks
    
    def display_info(self):
        print(f"\n Name: {self.name}\n Grade: {self.grade}\n Marks: {self.marks}")
    
s1 = Student("Jessy", 6, 89)
s1.display_info()