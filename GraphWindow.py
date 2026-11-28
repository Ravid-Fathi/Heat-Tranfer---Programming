import csv
import os
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QComboBox,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QFileDialog,
)
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure


class GraphWindow(QWidget):
    def __init__(self, main_window=None):
        self.main_window = main_window
        self.drawn_bodies = []
        super().__init__()
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Graph Window")

        main_layout = QHBoxLayout()

        self.figure = Figure()
        self.canvas = FigureCanvasQTAgg(self.figure)
        self.ax = self.figure.add_subplot(111)
        self.ax.set_xlabel("Time [s]")
        self.ax.set_ylabel("Temperature [°C]")
        main_layout.addWidget(self.canvas)

        controls_layout = QVBoxLayout()
        controls_layout.setAlignment(Qt.AlignTop)

        self.body_combo = QComboBox()
        self.body_combo.addItems(["Body 1", "Body 2"])
        self.draw_button = QPushButton("Draw")
        self.clear_button = QPushButton("Clear")
        self.export_button = QPushButton("Export to CSV")

        controls_layout.addWidget(self.body_combo)
        controls_layout.addWidget(self.draw_button)
        controls_layout.addWidget(self.clear_button)
        controls_layout.addWidget(self.export_button)
        main_layout.addLayout(controls_layout)

        self.setLayout(main_layout)
        self.draw_button.clicked.connect(self.draw_graph)
        self.clear_button.clicked.connect(self.clear_graph)
        self.export_button.clicked.connect(self.export_csv)

    def draw_graph(self):       
        if self.main_window is None:
            return
        if len(self.main_window.time_history) == 0:
            return

        selected_body = self.body_combo.currentText()
        if selected_body in self.drawn_bodies:
            return
        if selected_body == "Body 1":
            self.ax.plot(self.main_window.time_history, self.main_window.body1_temp_history, label="Body 1", color="red")
        else:
            self.ax.plot(self.main_window.time_history, self.main_window.body2_temp_history, label="Body 2", color="blue")
        
        self.drawn_bodies.append(selected_body)
        self.ax.set_title("Temperature vs Time")
        self.ax.legend()
        self.canvas.draw()

    def clear_graph(self):
        self.drawn_bodies.clear()
        self.ax.clear()
        self.ax.set_xlabel("Time [s]")
        self.ax.set_ylabel("Temperature [°C]")
        self.canvas.draw()
    
    def export_csv(self):
        if self.main_window is None:
            return
        if len(self.main_window.time_history) == 0:
            return

        file_path, _ = QFileDialog.getSaveFileName(self, "Save CSV", "data.csv", "CSV Files (*.csv)")
        if file_path:
            with open(file_path, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["Time [s]", "Body 1 Temp [°C]", "Body 2 Temp [°C]"])
                for i in range(len(self.main_window.time_history)):
                    writer.writerow([self.main_window.time_history[i], self.main_window.body1_temp_history[i], self.main_window.body2_temp_history[i]])
            os.startfile(file_path)

            
if __name__ == "__main__":
    app = QApplication([])
    window = GraphWindow()
    window.show()
    app.exec()