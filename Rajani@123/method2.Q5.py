# Q5. Create a class Course that:
# •	Tracks total courses created.
# •	Each course has a  and title, duration,enrolled_students.
# •	Provides a method to enroll a new student.
# •	Allows updating the minimum duration for a valid course across all instances.
# •	Has a static function to check if a given duration is realistic (not negative, not too large).
# Demonstrate:
# 1.	Creating multiple courses.
# 2.	Enrolling students.
# 3.	Updating minimum duration and checking durations.
class Course:
    total_courses=0
    minimum_duration=60
    def __init__(self,title,duration,enrolled_students=0):
        self.title = title
        self.duration=duration
        self.enrolled_students=enrolled_students
        Course.total_courses+=1
    def student(self,name,age,gender):
        self.enrolled_students+=1
        print(f"Student enrolled in {self.title}")
    @classmethod
    def up(cls,new):
        Course.minimum_duration=new
    @staticmethod
    def is_valid_duration(duration):
        return 0 < duration <= 1000
c1=Course("AI",80,20)
c2=Course("DSA",25,45)
Course.up(40)
print(Course.minimum_duration)
print(Course.total_courses)
print(Course.is_valid_duration(45))