# *1. What is Self Keyword in Python ?*
   - `self` represents the current instance of a class.
   - It is used inside instance methods to access instance attributes and call other methods.
   - It is not a Python keyword; it is just a convention, but it must be the first parameter of an instance method.

   Example:
   
   ```python
   class Student:
       def __init__(self, name):
           self.name = name

   student = Student("Vishant")
   print(student.name)
   ```
   ---------------- or -----------------

   -> it is a word or keyword that only understand by compiler
   -> working : self keyword used to hold properties (states and functions) of current object

    IMPORTANT: 

    Rules:

    1. Self keyword does'nt have own values
    2. We can use self keyword inside class block only
    3. we can use self keyword inside method also
    4. we can use slef keyword in constructor also 
    5. we can also use self eyword as a default parameter