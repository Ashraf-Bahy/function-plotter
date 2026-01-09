import sys
import numpy as np
from PySide2.QtWidgets import (QApplication, QMainWindow, QVBoxLayout, QHBoxLayout, QWidget, QLabel, QLineEdit, QPushButton, QMessageBox)
from PySide2.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import solver # Import our local logic file

class MplCanvas(FigureCanvas):
    def __init__(self, parent=None, width=5, height=4, dpi=100):
        self.fig = Figure(figsize=(width, height), dpi=dpi)
        self.axes = self.fig.add_subplot(111)
        super(MplCanvas, self).__init__(self.fig)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Function Plotter & Solver")
        self.resize(900, 700)

        # Main Layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)

        # --- Input Section ---
        input_layout = QHBoxLayout()
        
        # Function 1 Input
        self.input1 = QLineEdit()
        self.input1.setPlaceholderText("e.g., 5*x^2")
        input_layout.addWidget(QLabel("Function 1 (f(x)):"))
        input_layout.addWidget(self.input1)

        # Function 2 Input
        self.input2 = QLineEdit()
        self.input2.setPlaceholderText("e.g., x + 10")
        input_layout.addWidget(QLabel("Function 2 (g(x)):"))
        input_layout.addWidget(self.input2)

        # Plot Button
        self.plot_btn = QPushButton("Plot & Solve")
        self.plot_btn.clicked.connect(self.process_plot)
        input_layout.addWidget(self.plot_btn)

        layout.addLayout(input_layout)

        # --- Matplotlib Canvas ---
        self.canvas = MplCanvas(self, width=5, height=4, dpi=100)
        layout.addWidget(self.canvas)

        # Instructions Label
        instructions = QLabel("Supported: +, -, *, /, ^, sqrt(), log10(). Example: 5*x^2 + 2*x")
        instructions.setAlignment(Qt.AlignCenter)
        instructions.setStyleSheet("color: gray; font-style: italic;")
        layout.addWidget(instructions)

    def show_error(self, message):
        msg = QMessageBox()
        msg.setIcon(QMessageBox.Warning)
        msg.setText("Input Error")
        msg.setInformativeText(message)
        msg.setWindowTitle("Error")
        msg.exec_()

    def process_plot(self):
        txt1 = self.input1.text().strip()
        txt2 = self.input2.text().strip()

        if not txt1 or not txt2:
            self.show_error("Please enter both functions.")
            return

        try:
            # 1. Parse Inputs
            expr1, func1 = solver.parse_expression(txt1)
            expr2, func2 = solver.parse_expression(txt2)

            # 2. Find Intersections (symbolic)
            intersections = solver.find_intersections(expr1, expr2)

            # 3. Prepare Plot Data
            # Determine range dynamically based on intersections, or default to -10, 10
            if intersections:
                min_x = min(intersections) - 5
                max_x = max(intersections) + 5
            else:
                min_x, max_x = -10, 10
            
            x_vals = np.linspace(min_x, max_x, 400)
            
            # Evaluate functions safely for plotting
            try:
                y1_vals = func1(x_vals)
                y2_vals = func2(x_vals)
            except Exception as e:
                # Handle domain errors (e.g. sqrt of negative)
                self.show_error(f"Math Domain Error during plotting: {str(e)}")
                return

            # Broadcast scalar results (e.g. if f(x) = 5) to match x array shape
            if np.isscalar(y1_vals): y1_vals = np.full_like(x_vals, y1_vals)
            if np.isscalar(y2_vals): y2_vals = np.full_like(x_vals, y2_vals)

            # 4. Draw Plot
            self.canvas.axes.cla() # Clear previous
            self.canvas.axes.plot(x_vals, y1_vals, label=f"f(x)={txt1}")
            self.canvas.axes.plot(x_vals, y2_vals, label=f"g(x)={txt2}")

            # Annotate Intersections
            for ix in intersections:
                iy = float(expr1.subs(solver.sp.symbols('x'), ix))
                self.canvas.axes.plot(ix, iy, 'ro') # Red dot
                self.canvas.axes.annotate(f"({ix:.2f}, {iy:.2f})", 
                                          (ix, iy), 
                                          textcoords="offset points", 
                                          xytext=(0,10), 
                                          ha='center')

            self.canvas.axes.legend()
            self.canvas.axes.grid(True)
            self.canvas.axes.set_title("Function Intersection Plot")
            self.canvas.draw()

        except ValueError as e:
            self.show_error(str(e))
        except Exception as e:
            self.show_error(f"An unexpected error occurred: {str(e)}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())