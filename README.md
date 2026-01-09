# Function Plotter & Solver

A robust Python desktop application that allows users to input two mathematical functions and visualize them on an interactive plot. Built with **PySide2** (Qt for Python) and **Matplotlib**.

## 🚀 Features

* **Dual Function Plotting:** visualizes two arbitrary functions of $x$ (e.g., $5x^3 + 2x$) simultaneously.
* **Interactive plotting:** Uses Matplotlib's backend for high-quality, zoomable figures.
* **Input Validation:** logical checks for empty inputs and mathematical syntax errors.
* **Automated Testing:** includes a full test suite using `pytest` and `pytest-qt` to ensure GUI stability.

## 📸 Screenshots

### Working Example
*The application plotting two valid functions successfully.*
![Working Example](working_example.png)

### Error Handling
*The application validating input and displaying a warning for empty fields.*
![Error Example](error_example.png)

## 🛠️ Installation

### Prerequisites
* Python 3.8+
* Pip or Conda

### Setup
1.  **Clone the repository.**

2.  **Install dependencies:**
    You can install the required libraries using pip:
    ```bash
    pip install PySide2 matplotlib numpy pytest pytest-qt
    ```

## 🏃‍♂️ Usage

To start the application, simply run the main script:

```bash
python main.py
```

1.  **Enter your first function in Function 1 (e.g., x^2).**
2.  **Enter your second function in Function 2 (e.g., x + 5).**
3.  **Click Plot & Solve.**

## 🧪 Testing
This project uses pytest for automated GUI testing.

**Note**: Because this project uses PySide2, you must explicitly set the QT_API environment variable when running tests to avoid conflicts with other installed Qt versions.

Run the tests using this command:

```bash
QT_API=pyside2 pytest test_app.py
```