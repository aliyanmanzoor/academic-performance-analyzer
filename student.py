class Students:
    def __init__(self, student_id, name, courses=None):
        self.student_id = student_id
        self.name = name
        self.courses = courses if courses else{}

    def add_course(self, course_name, marks):
        self.courses[course_name] = marks

    def calculate_gpa(self):
        if not self.courses:
            return 0.0
        
        total_marks = sum(self.courses.values())
        avg = total_marks / len(self.courses)
        gpa = (avg / 100) * 4
        return round(gpa,2)

    def to_dict(self):
        return {
            "id": self.student_id,
            "name": self.name,
            "courses": self.courses,
            "gpa": self.calculate_gpa()
        }