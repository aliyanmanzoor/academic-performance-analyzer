class PerformaneAnalytics:
    @staticmethod
    def get_rankings(students):
        return sorted(students, key=lambda s: s.calculate_gpa(), reverse=True)
    
    @staticmethod
    def get_class_average(students):
        if not students:
            return 0.0
        total_gpa = sum(s.calculate_gpa() for s in students)
        return round(total_gpa / len(students), 2)