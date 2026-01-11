# Python Week 1 - Learning Summary

Welcome to Python Week 1! This folder contains fundamental Python concepts and practical projects that demonstrate key programming principles.

## 📚 Topics Covered

### 1. **Variables** (`variables.py`)
Learn how to store and manage data in Python.

- **Variable Assignment**: Creating variables and assigning values
  ```python
  site_name = "Power Learn Project"
  ```
- **Reassigning Variables**: Updating variable values
  ```python
  site_name = "Advanced Power Learn"
  ```
- **Multiple Assignment**: Assigning multiple values at once
  ```python
  a, b, c = 5, 7, "Hello World"
  ```
- **Case Sensitivity**: Python distinguishes between uppercase and lowercase variable names
  ```python
  num = 55
  Num = 510  # Different variable!
  ```

### 2. **Data Types** (`data-types.py`)
Understanding different types of data in Python.

- **Numeric Types**:
  - Integers: `num1 = 55`
  - Floats: `num2 = 5.3`

- **String**: Text data
  ```python
  greeting = "Hello, World!"
  ```

- **List**: Ordered, mutable collection
  ```python
  languages = ["Python", "Java", "C++"]
  languages[0]  # Access first element
  ```

- **Tuple**: Ordered, immutable collection
  ```python
  coordinates = (10.0, 20.0)
  ```

- **Set**: Unordered, unique elements
  ```python
  fruits = {"apple", "banana", "cherry"}
  ```

- **Dictionary**: Key-value pairs
  ```python
  capital_city = {"USA": "Washington, D.C.", "France": "Paris"}
  ```

### 3. **Operators** (`operators.py`)
Performing operations on data.

- **Arithmetic Operators**:
  - Addition: `10 + 5 = 15`
  - Subtraction: `10 - 5 = 5`
  - Multiplication: `10 * 5 = 50`
  - Division: `10 / 5 = 2.0`
  - Modulus (remainder): `10 % 5 = 0`
  - Exponentiation: `10 ** 5 = 100000`

### 4. **User Input & String Formatting** (`personalized-greeting-app.py`)
Creating interactive programs that respond to user input.

- **Input Function**: Get data from users
  ```python
  name = input("What's your name? ")
  ```
- **String Formatting**: Display dynamic content using f-strings
  ```python
  print(f"Hello, {name}! Your favorite color is {color}.")
  ```

### 5. **Functions & Modules** (`joke-generator.py`)
Building reusable code blocks and using built-in modules.

- **Function Definition**: Create reusable code
  ```python
  def joke_generator():
      # Function code here
  ```
- **Using Modules**: Import and use built-in Python modules
  ```python
  import random
  joke = random.choice(jokes)
  ```

### 6. **Control Flow & Data Structures** (`simple-quiz-game.py`)
Building interactive programs with logic and decision-making.

- **Loops**: Iterate through collections
  ```python
  for q in questions:
      # Process each question
  ```
- **Conditional Statements**: Make decisions
  ```python
  if answer.upper() == q["answer"]:
      print("✅ Correct!")
  ```
- **Lists & Dictionaries**: Store structured data
  ```python
  questions = [
      {"question": "...", "options": [...], "answer": "C"}
  ]
  ```
- **Recursion**: Call functions within themselves
  ```python
  if play_again == "yes":
      quiz_game()  # Restart the game
  ```

## 🎯 Key Concepts Learned

✅ Variables and data types  
✅ Arithmetic and comparison operators  
✅ User input and output  
✅ String formatting with f-strings  
✅ Working with collections (lists, tuples, sets, dictionaries)  
✅ Defining and calling functions  
✅ Using built-in modules (random)  
✅ Control flow (if/else, loops)  
✅ Recursion  

## 🚀 How to Run the Programs

1. **Variables & Data Types**:
   ```bash
   python variables.py
   python data-types.py
   python operators.py
   ```

2. **Interactive Programs**:
   ```bash
   python personalized-greeting-app.py
   python joke-generator.py
   python simple-quiz-game.py
   ```

## 💡 Tips for Success

- **Practice**: Try modifying the code and experimenting with different inputs
- **Explore**: Add more jokes to the joke generator or more questions to the quiz
- **Combine**: Try merging concepts to create new programs
- **Understand**: Make sure you understand why each line of code does what it does

## 🔧 Next Steps

Now that you've learned the basics:
- Build more complex programs combining multiple concepts
- Explore file handling (reading and writing files)
- Learn about classes and object-oriented programming
- Discover advanced data structures and algorithms

---

**Happy Coding! 🐍**
