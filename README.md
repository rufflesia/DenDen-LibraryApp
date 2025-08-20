# DenDen-LibraryApp
Python based library application using OOP.

## Description
This project is developed in **3 steps**, each building on the previous one.  
Every step comes with its own implementation and test file.  

- **Step 1** → `step_1.py`  
- **Step 2** → `step_2.py`  
- **Step 3 (Final)** → `main.py`  

---

## Installation
Clone the repository:

```bash
git clone https://github.com/username/MyProject.git
cd MyProject
```

Make sure you have **Python 3.8+** installed.  
If there is a `requirements.txt` file, install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Code
You can run each step separately:

```bash
# Run Step 1
python step_1.py

# Run Step 2
python step_2.py

# Run Step 3 (final / main)
python main.py
```

---

## Running Tests 
To run **all tests**:

```bash
pytest tests/
```

To run tests for a specific step:

```bash
pytest tests/test_step_1.py
pytest tests/test_step_2.py
pytest tests/test_main.py
```

---

## Project Structure
```
MyProject/
│
├── step_1.py
├── step_2.py
├── main.py
│
├── tests/
│   ├── test_step_1.py
│   ├── test_step_2.py
│   └── test_main.py
│
└── README.md
```
