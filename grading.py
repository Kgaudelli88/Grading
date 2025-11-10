# Student Grading System
# Part 1: Class Definition

class Student:
    """
    A class to represent a student with name, email, and grades.
    
    Attributes:
        name (str): The student's full name
        email (str): The student's email address
        grades (list): A list of integer grades
    """
    
    def __init__(self, name, email, grades=None):
        """
        Initialize a Student object.
        
        Args:
            name (str): The student's full name
            email (str): The student's email address
            grades (list, optional): List of integer grades. Defaults to empty list.
        """
        self.name = name
        self.email = email
        self.grades = grades if grades is not None else []
    
    def __str__(self):
        """Return a string representation of the student."""
        return f"Student: {self.name} ({self.email}) - Grades: {self.grades}"
    
    def __repr__(self):
        """Return a detailed string representation for debugging."""
        return f"Student(name='{self.name}', email='{self.email}', grades={self.grades})"
    
    def add_grade(self, grade):
        """
        Add a grade to the student's grades list.
        
        Args:
            grade (int): The grade to add (should be an integer)
        """
        self.grades.append(grade)
    
    def average_grade(self):
        """
        Calculate and return the average of all grades.
        
        Returns:
            float: The average grade, or 0.0 if no grades exist
        """
        if not self.grades:
            return 0.0
        return sum(self.grades) / len(self.grades)
    
    def display_info(self):
        """
        Print the student's name, email, and grades in a formatted way.
        """
        print(f"Student Information:")
        print(f"  Name: {self.name}")
        print(f"  Email: {self.email}")
        print(f"  Grades: {self.grades}")
        if self.grades:
            print(f"  Average: {self.average_grade():.2f}")
        else:
            print(f"  Average: No grades available")
    
    def grades_tuple(self):
        """
        Return the grades as a tuple (immutable version of grades list).
        
        Returns:
            tuple: A tuple containing all the student's grades
        """
        return tuple(self.grades)


# Example usage and testing
if __name__ == "__main__":
    print("🎓 STUDENT CLASS DEMONSTRATION")
    print("=" * 40)
    
    # Create student instances
    print("\n📝 Creating Student Objects:")
    print("-" * 30)
    
    # Student with initial grades
    student1 = Student("Kelvin Gaudelli", "kelvin.gaudelli@email.com", [85, 92, 78, 90])
    print(f"Student 1: {student1}")
    
    # Student without initial grades (empty list)
    student2 = Student("Khordyn Hamilton", "khordyn.hamilton@email.com")
    print(f"Student 2: {student2}")
    
    # Student with some grades
    student3 = Student("Paris Edwards", "paris.edwards@email.com", [95, 88, 91])
    print(f"Student 3: {student3}")
    
    print(f"\n🔍 Accessing Individual Attributes:")
    print("-" * 35)
    print(f"Student 1 Name: {student1.name}")
    print(f"Student 1 Email: {student1.email}")
    print(f"Student 1 Grades: {student1.grades}")
    
    print(f"\n📊 Student Grades Summary:")
    print("-" * 30)
    for i, student in enumerate([student1, student2, student3], 1):
        grade_count = len(student.grades)
        if grade_count > 0:
            avg_grade = sum(student.grades) / grade_count
            print(f"Student {i}: {student.name} has {grade_count} grades (Average: {avg_grade:.1f})")
        else:
            print(f"Student {i}: {student.name} has no grades yet")
    
    print(f"\n✅ Class Definition Complete!")
    print("The Student class has been successfully created with:")
    print("• name (string) attribute")
    print("• email (string) attribute") 
    print("• grades (list of integers) attribute")
    
    print(f"\n🔧 TESTING NEW METHODS")
    print("=" * 40)
    
    # Test add_grade method
    print(f"\n➕ Testing add_grade() method:")
    print("-" * 35)
    print(f"Kelvin's grades before: {student2.grades}")
    student2.add_grade(87)
    student2.add_grade(94)
    student2.add_grade(81)
    print(f"Kelvin's grades after adding 87, 94, 81: {student2.grades}")
    
    # Test average_grade method
    print(f"\n📊 Testing average_grade() method:")
    print("-" * 35)
    print(f"Kelvin's average: {student1.average_grade():.2f}")
    print(f"Khordyn's average: {student2.average_grade():.2f}")
    print(f"Paris's average: {student3.average_grade():.2f}")
    
    # Test student with no grades
    empty_student = Student("Trinity Geiger", "trinity.geiger@email.com")
    print(f"Empty student average: {empty_student.average_grade():.2f}")
    
    # Test display_info method
    print(f"\n📋 Testing display_info() method:")
    print("-" * 35)
    student1.display_info()
    print()
    student2.display_info()
    print()
    empty_student.display_info()
    
    print(f"\n" + "="*60)
    print("🎓 PART 3: CREATING AND MANAGING STUDENT OBJECTS")
    print("="*60)
    
    # Create 3 student objects with different names, emails, and initial grades
    print(f"\n📝 Creating 3 New Student Objects:")
    print("-" * 40)
    
    # Student 1: Ken Gabriel
    ken = Student("Ken Gabriel", "ken.gabriel@university.edu", [88, 92, 85])
    print(f"Created: {ken.name} with initial grades: {ken.grades}")
    
    # Student 2: Shere Paris
    shere = Student("Shere Paris", "shere.paris@university.edu", [76, 89, 94, 82])
    print(f"Created: {shere.name} with initial grades: {shere.grades}")
    
    # Student 3: Jeremy White
    jeremy = Student("Jeremy White", "jeremy.white@university.edu", [95, 87])
    print(f"Created: {jeremy.name} with initial grades: {jeremy.grades}")
    
    # Add 2 new grades to each student using add_grade method
    print(f"\n➕ Adding 2 New Grades to Each Student:")
    print("-" * 45)
    
    # Add grades to Ken
    print(f"Adding grades 90 and 87 to {ken.name}")
    ken.add_grade(90)
    ken.add_grade(87)
    print(f"  {ken.name}'s updated grades: {ken.grades}")
    
    # Add grades to Shere
    print(f"Adding grades 91 and 85 to {shere.name}")
    shere.add_grade(91)
    shere.add_grade(85)
    print(f"  {shere.name}'s updated grades: {shere.grades}")
    
    # Add grades to Jeremy
    print(f"Adding grades 93 and 89 to {jeremy.name}")
    jeremy.add_grade(93)
    jeremy.add_grade(89)
    print(f"  {jeremy.name}'s updated grades: {jeremy.grades}")
    
    # Print information and average grade for each student using display_info
    print(f"\n📋 Student Information and Averages:")
    print("-" * 45)
    
    print("STUDENT 1:")
    ken.display_info()
    
    print(f"\nSTUDENT 2:")
    shere.display_info()
    
    print(f"\nSTUDENT 3:")
    jeremy.display_info()

    
    print(f"\n" + "="*60)
    print("📚 PART 4: ADVANCED DATA STRUCTURES AND FUNCTIONS")
    print("="*60)
    
    # Create a dictionary that maps each student's email to their corresponding Student object
    print(f"\n📧 Creating Student Dictionary (Email -> Student Object):")
    print("-" * 55)
    
    student_dict = {
        ken.email: ken,
        shere.email: shere,
        jeremy.email: jeremy
    }
    
    print("Created student_dict mapping:")
    for email, student in student_dict.items():
        print(f"  {email} -> {student.name}")
    
    # Write a function to retrieve student object from dictionary safely using .get()
    def get_student_by_email(email):
        """
        Retrieve a student object from the dictionary safely using .get().
        
        Args:
            email (str): The email address to search for
            
        Returns:
            Student: The student object if found, None otherwise
        """
        return student_dict.get(email)
    
    print(f"\n🔍 Testing get_student_by_email() Function:")
    print("-" * 45)
    
    # Test with existing emails
    test_emails = [
        "ken.gabriel@university.edu",
        "shere.paris@university.edu", 
        "jeremy.white@university.edu",
        "nonexistent@university.edu"  # This should return None
    ]
    
    for email in test_emails:
        student = get_student_by_email(email)
        if student:
            print(f"✅ Found: {email} -> {student.name} (Average: {student.average_grade():.2f})")
        else:
            print(f"❌ Not found: {email} -> None")
    
    # Create a set of all unique grades across all students
    print(f"\n🎯 Creating Set of All Unique Grades:")
    print("-" * 40)
    
    # Method 1: Using set comprehension
    all_unique_grades = {grade for student in student_dict.values() for grade in student.grades}
    
    print(f"All unique grades across all students:")
    print(f"Set: {sorted(all_unique_grades)}")
    
    print(f"\n" + "="*60)
    print("🔒 PART 5: TUPLE IMMUTABILITY DEMONSTRATION")
    print("="*60)
    
    # Test the new grades_tuple() method
    print(f"\n📋 Testing grades_tuple() Method:")
    print("-" * 40)
    
    # Show grades as list vs tuple for each student
    test_students = [ken, shere, jeremy]
    for i, student in enumerate(test_students, 1):
        grades_list = student.grades
        grades_tuple = student.grades_tuple()
        
        print(f"Student {i}: {student.name}")
        print(f"  Grades as list:  {grades_list} (type: {type(grades_list).__name__})")
        print(f"  Grades as tuple: {grades_tuple} (type: {type(grades_tuple).__name__})")
        print()
    
    # Demonstrate list mutability vs tuple immutability
    print(f"🔄 Demonstrating List Mutability vs Tuple Immutability:")
    print("-" * 55)
    
    # Use Ken's grades for demonstration
    ken_grades_list = ken.grades
    ken_grades_tuple = ken.grades_tuple()
    
    print(f"Original Ken's grades:")
    print(f"  List:  {ken_grades_list}")
    print(f"  Tuple: {ken_grades_tuple}")
    
    # Show that tuples are immutable (cannot be changed)
    print(f"\n🔒 Tuples are IMMUTABLE - Cannot be modified:")
    print(f"Attempting to change first grade in tuple from {ken_grades_tuple[0]} to 100...")
    
    try:
        ken_grades_tuple[0] = 100  # This will raise a TypeError
        print("Success! Tuple was modified.")  # This line should never execute
    except TypeError as e:
        print(f"❌ Failed as expected! Error: {e}")
        print(f"   Tuple remains unchanged: {ken_grades_tuple}")
    
    test_tuple = jeremy.grades_tuple()
    print(f"Testing with Jeremy's grades tuple: {test_tuple}")
    
    # Test trying to append to tuple
    print(f"\n1. Attempting to append to tuple...")
    try:
        test_tuple.append(100)  # This will raise AttributeError
    except AttributeError as e:
        print(f"   ❌ Failed: {e}")
    
    # Test trying to remove from tuple
    print(f"\n2. Attempting to remove from tuple...")
    try:
        test_tuple.remove(95)  # This will raise AttributeError
    except AttributeError as e:
        print(f"   ❌ Failed: {e}")
    
    # Test trying to clear tuple
    print(f"\n3. Attempting to clear tuple...")
    try:
        test_tuple.clear()  # This will raise AttributeError
    except AttributeError as e:
        print(f"   ❌ Failed: {e}")

    
    print(f"\n" + "="*60)
    print("📝 PART 6: LIST OPERATIONS DEMONSTRATION")
    print("="*60)
    

    
    # Remove the last grade from each student's grades list using .pop()
    print(f"🗑️ Removing Last Grade from Each Student using .pop():")
    print("-" * 55)
    
    removed_grades = {}  # Store removed grades for reference
    
    for student in test_students:
        if student.grades:  # Only pop if there are grades
            removed_grade = student.grades.pop()  # Remove and return last grade
            removed_grades[student.name] = removed_grade
            print(f"✅ {student.name}: Removed grade {removed_grade}")
            print(f"   Updated grades: {student.grades}")
        else:
            print(f"❌ {student.name}: No grades to remove")
        print()
    
    # Access and print the first and last grade for each student
    print(f"🎯 Accessing First and Last Grades After .pop():")
    print("-" * 50)
    
    for i, student in enumerate(test_students, 1):
        print(f"Student {i}: {student.name}")
        print(f"  Current grades: {student.grades}")
        
        if student.grades:
            first_grade = student.grades[0]
            last_grade = student.grades[-1]
            print(f"  First grade: {first_grade}")
            print(f"  Last grade: {last_grade}")
            
            # Show different ways to access first and last elements
            print(f"  Alternative access methods:")
            print(f"    First: student.grades[0] = {student.grades[0]}")
            print(f"    Last:  student.grades[-1] = {student.grades[-1]}")
            print(f"    Last:  student.grades[len(student.grades)-1] = {student.grades[len(student.grades)-1]}")
        else:
            print(f"  ❌ No grades available to access")
        print()
    
    # Print the number of grades each student has using len()
    print(f"📏 Number of Grades Each Student Has using len():")
    print("-" * 50)
    
    for i, student in enumerate(test_students, 1):
        grade_count = len(student.grades)
        removed_grade = removed_grades.get(student.name, "None")
        
        print(f"Student {i}: {student.name}")
        print(f"  Current number of grades: {grade_count}")
        print(f"  Removed grade was: {removed_grade}")
        print(f"  len(student.grades) = {len(student.grades)}")
        
  