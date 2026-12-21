#  Self - Keyword in Python 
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


# Constructor in python programming
is a special type of method without return type , private variables and methods (data members)
        
    * Working:
        1) Initializedan object
        2) Used to load states and behaviours inside an object
    * Rules:
        1) Do not support return type.
        2) we can use 'self' keyword inside the constructor.
        3) we can create nth no of constructor & one single class.
        4) Traditionally constructor overiding and overloading is restricted but we can achieve through keyword length arguments.


###  Syntax of Constructor : 

```python
def __init__(self,parameter)
```

### Private Variable 

 Notations

1. Private :  ```__Variable_name__``` : only within that class
2. Protected : ```_Variable_name_``` : same class and inherited class
3. Public : ```variable_name``` : anyone can access


###  Types of constructor

#### 1. Default Constructor

    - a constructor called without parameters or without formal arguments and self keywords called as default parameter