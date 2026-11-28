from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QSlider,
    QDoubleSpinBox,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
)

from GraphWindow import GraphWindow
from AboutWindow import AboutWindow

class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        self.graph_window = None
        self.about_window = None
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Heat Transfer")
        top_layout = QHBoxLayout()

        self.left_slider = QSlider(Qt.Vertical)
        self.left_slider.setRange(0, 200)
        self.left_slider.setValue(200)

        self.left_body_box = QLabel()
        self.left_body_box.setFixedSize(120, 180)
        self.left_body_box.setStyleSheet("background-color: rgb(255, 0, 0);")

        center_layout = QVBoxLayout()
        conductivity_label = QLabel("Conductivity")
        conductivity_label.setAlignment(Qt.AlignCenter)
        self.conductivity_box = QDoubleSpinBox()
        self.conductivity_box.setRange(0.01, 100.0)
        self.conductivity_box.setValue(1.00)
        self.conductivity_box.setDecimals(2)
        self.conductivity_box.setSuffix(" J/s°C")

        bar_label = QLabel()
        bar_label.setFixedHeight(30)
        bar_label.setFixedWidth(180)
        bar_label.setStyleSheet("background-color: gray;")

        center_layout.addWidget(conductivity_label)
        center_layout.addWidget(self.conductivity_box)
        center_layout.addWidget(bar_label)
        center_layout.setAlignment(Qt.AlignCenter)

        self.right_body_box = QLabel()
        self.right_body_box.setFixedSize(120, 180)
        self.right_body_box.setStyleSheet("background-color: rgb(0, 0, 0);")

        self.right_slider = QSlider(Qt.Vertical)
        self.right_slider.setRange(0, 200)
        self.right_slider.setValue(0)

        top_layout.addWidget(self.left_slider)
        top_layout.addWidget(self.left_body_box)
        top_layout.addLayout(center_layout)
        top_layout.addWidget(self.right_body_box)
        top_layout.addWidget(self.right_slider)

        bottom_layout = QGridLayout()

        left_temp_label = QLabel("Temp.")
        self.left_temp_box = QDoubleSpinBox()
        self.left_temp_box.setRange(0.0, 200.0)
        self.left_temp_box.setValue(200.0)
        self.left_temp_box.setDecimals(1)
        self.left_temp_box.setSuffix(" °C")
        self.left_temp_box.setReadOnly(True)
        self.left_temp_box.setButtonSymbols(QDoubleSpinBox.NoButtons)

        left_mass_label = QLabel("Mass")
        self.left_mass_box = QDoubleSpinBox()
        self.left_mass_box.setRange(0.01, 1000.0)
        self.left_mass_box.setValue(10.00)
        self.left_mass_box.setDecimals(2)
        self.left_mass_box.setSuffix(" kg")

        left_heat_cap_label = QLabel("H. Cap.")
        self.left_heat_cap_box = QDoubleSpinBox()
        self.left_heat_cap_box.setRange(0.01, 100.0)
        self.left_heat_cap_box.setValue(0.40)
        self.left_heat_cap_box.setDecimals(2)
        self.left_heat_cap_box.setSuffix(" J/kg°C")

        bottom_layout.addWidget(left_temp_label, 0, 0)
        bottom_layout.addWidget(self.left_temp_box, 0, 1)
        bottom_layout.addWidget(left_mass_label, 1, 0)
        bottom_layout.addWidget(self.left_mass_box, 1, 1)
        bottom_layout.addWidget(left_heat_cap_label, 2, 0)
        bottom_layout.addWidget(self.left_heat_cap_box, 2, 1)

        button_layout = QVBoxLayout()
        self.start_button = QPushButton("Start")
        self.start_button.setCheckable(True)
        self.start_button.setStyleSheet("color: green;")
        self.graphs_button = QPushButton("Graphs")
        self.about_button = QPushButton("About")
        button_layout.addWidget(self.start_button)
        button_layout.addWidget(self.graphs_button)
        button_layout.addWidget(self.about_button)
        bottom_layout.addLayout(button_layout, 0, 2, 3, 1)

        right_temp_label = QLabel("Temp.")
        self.right_temp_box = QDoubleSpinBox()
        self.right_temp_box.setRange(0.0, 200.0)
        self.right_temp_box.setValue(0.0)
        self.right_temp_box.setDecimals(1)
        self.right_temp_box.setSuffix(" °C")
        self.right_temp_box.setReadOnly(True)
        self.right_temp_box.setButtonSymbols(QDoubleSpinBox.NoButtons)

        right_mass_label = QLabel("Mass")
        self.right_mass_box = QDoubleSpinBox()
        self.right_mass_box.setRange(0.01, 1000.0)
        self.right_mass_box.setValue(10.00)
        self.right_mass_box.setDecimals(2)
        self.right_mass_box.setSuffix(" kg")

        right_heat_cap_label = QLabel("H. Cap.")
        self.right_heat_cap_box = QDoubleSpinBox()
        self.right_heat_cap_box.setRange(0.01, 100.0)
        self.right_heat_cap_box.setValue(0.40)
        self.right_heat_cap_box.setDecimals(2)
        self.right_heat_cap_box.setSuffix(" J/kg°C")

        bottom_layout.addWidget(right_temp_label, 0, 3)
        bottom_layout.addWidget(self.right_temp_box, 0, 4)
        bottom_layout.addWidget(right_mass_label, 1, 3)
        bottom_layout.addWidget(self.right_mass_box, 1, 4)
        bottom_layout.addWidget(right_heat_cap_label, 2, 3)
        bottom_layout.addWidget(self.right_heat_cap_box, 2, 4)

        main_layout = QVBoxLayout()
        main_layout.addLayout(top_layout)
        main_layout.addLayout(bottom_layout)
        self.setLayout(main_layout)
        self.graphs_button.clicked.connect(self.open_graph_window)
        self.about_button.clicked.connect(self.open_about_window)

        self.left_slider.valueChanged.connect(self.left_temperature_changed)
        self.right_slider.valueChanged.connect(self.right_temperature_changed)

    def open_graph_window(self):
        if self.graph_window is None:
            self.graph_window = GraphWindow(self)
        self.graph_window.show()

    def open_about_window(self):
        if self.about_window is None:
            self.about_window = AboutWindow()
        self.about_window.show()

    def left_temperature_changed(self):
        temp = self.left_slider.value()
        self.left_temp_box.setValue(temp)
        red = int((temp / 200) * 255)
        self.left_body_box.setStyleSheet(f"background-color: rgb({red}, 0, 0);")

    def right_temperature_changed(self):
        temp = self.right_slider.value()
        self.right_temp_box.setValue(temp)
        red = int((temp / 200) * 255)
        self.right_body_box.setStyleSheet(f"background-color: rgb({red}, 0, 0);")

if __name__ == "__main__":
    app = QApplication([])
    window = HeatTransfer()
    window.show()
    app.exec()