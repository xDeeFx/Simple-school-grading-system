from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def display_Role(self):
        pass

class Student(Person):
    def __init__(self, name):
        super().__init__(name)
        self.__grades = []

    def add_Grade(self, grade):
        if 2 <= grade <= 5:
            self.__grades.append(grade)
        else:
            print("invalid grade")
    
    @property
    def gpa(self):
        if not self.__grades:
            return 0.0
        return sum(self.__grades / len(self.__grades))
    
    def display_Role(self):
        return "Student: " + self.name\

class Professor(Person):
    def __init__(self, name, department, salary):
        super().__init__(name)
        self.department = department
        self.salary = salary
    
    def display_Role(self):
        return f"Professor: {self.name}, Department: {self.department}, Salary: {self.salary}"
    
class Course:
    def __init__(self, course_name):
        self.course_name = course_name
        self.enrolled_students = []

    def enroll_student(self, student):
        if isinstance(student, Student):
            self.enrolled_students.append(student)
    
    def generate_roster(self):
        print(f"Class roster for {self.course_name}")
        for student in self.enrolled_students:
            print(f"- {student.name}")

if __name__ == "__main__":
    
    s1 = Student("Jan Kowalski")
    s1.add_Grade(4)
    s1.add_Grade(5)
    s1.add_Grade(2)

    s2 = Student("ALicja Krakowian")
    s2.add_Grade(5)
    s2.add_Grade(6) 
    s2.add_Grade(3)

    prof = Professor("Marek Kwiatkowski", "informatyka", 10000)

    python_course = Course("kurs python")
    python_course.enroll_student(s1)
    python_course.enroll_student(s2)
    python_course.generate_roster()

    print(s1.display_Role())
    print(s2.display_Role())
    print(prof.display_Role())