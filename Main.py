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
    QCheckBox,
)


from GraphWindow import GraphWindow
from AboutWindow import AboutWindow
from PySide6.QtCore import Qt, QTimer
from Body import Body
from ConductorWindow import ConductorWindow
from pathlib import Path

class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        self.graph_window = None
        self.about_window = None
        self.conductor_window = None
        self.setupUI()

        self.body1 = None
        self.body2 = None
        self.dt = 0.1
        self.current_time = 0.0
        self.time_history = []
        self.body1_temp_history = []
        self.body2_temp_history = []

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.timer_method)

    def setupUI(self):
        self.setWindowTitle("Heat Transfer")
        self.heat_flow_phase = 0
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

        self.conductor_button = QPushButton("Select Material")
        center_layout.addWidget(self.conductor_button)

        bar_label = QLabel()
        self.bar_label = bar_label
        bar_label.setObjectName("bar_label")
        bar_label.setFixedHeight(30)
        bar_label.setFixedWidth(180)
        style_path = Path(__file__).with_name("style.qss")
        with style_path.open("r", encoding="utf-8") as style_file:
            self.setStyleSheet(style_file.read())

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
        self.left_temp_box.setSingleStep(0.1)
        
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
        self.right_temp_box.setSingleStep(0.1)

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
        self.start_button.toggled.connect(self.start_stop_button_method)
        self.left_temp_box.valueChanged.connect(self.left_temp_box_changed)
        self.right_temp_box.valueChanged.connect(self.right_temp_box_changed)

        self.auto_stop_checkbox = QCheckBox("Auto-stop at equilibrium")
        center_layout.addWidget(self.auto_stop_checkbox)

        self.conductor_button.clicked.connect(self.open_conductor_window)
        self.update_bar_animation(
            self.left_temp_box.value(), self.right_temp_box.value(), False
        )

    def update_bar_animation(self, t1, t2, is_running):
        left = f"rgb({int((t1 / 200.0) * 255)}, 0, 0)"
        right = f"rgb({int((t2 / 200.0) * 255)}, 0, 0)"
        stops = [f"stop: 0 {left}"]
        if is_running and t1 != t2:
            phase = (self.heat_flow_phase % 100) / 100
            position = 0.08 + 0.84 * phase if t1 > t2 else 0.92 - 0.84 * phase
            stops.append(f"stop: {position:.3f} rgba(255, 185, 90, 150)")
        stops.append(f"stop: 1 {right}")
        self.bar_label.setStyleSheet(
            "background: qlineargradient(x1: 0, y1: 0, x2: 1, y2: 0, "
            + ", ".join(stops) + ");"
        )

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

    def start_stop_button_method(self, checked):
        if checked:
            self.start_button.setText("Stop")
            self.start_button.setStyleSheet("color: red;")

            mass1 = self.left_mass_box.value()
            heat_cap1 = self.left_heat_cap_box.value()
            temp1 = self.left_temp_box.value()
            self.body1 = Body(mass1, heat_cap1, temp1)

            mass2 = self.right_mass_box.value()
            heat_cap2 = self.right_heat_cap_box.value()
            temp2 = self.right_temp_box.value()
            self.body2 = Body(mass2, heat_cap2, temp2)

            self.current_time = 0.0
            self.time_history = [0.0]
            self.body1_temp_history = [temp1]
            self.body2_temp_history = [temp2]

            self.left_slider.setEnabled(False)
            self.right_slider.setEnabled(False)
            self.left_temp_box.setEnabled(False)
            self.right_temp_box.setEnabled(False)
            self.left_mass_box.setEnabled(False)
            self.right_mass_box.setEnabled(False)
            self.left_heat_cap_box.setEnabled(False)
            self.right_heat_cap_box.setEnabled(False)
            self.conductivity_box.setEnabled(False)

            self.timer.start(100)
        else:
            self.timer.stop()
            self.start_button.setText("Start")
            self.start_button.setStyleSheet("color: green;")

            self.left_slider.setEnabled(True)
            self.right_slider.setEnabled(True)
            self.left_temp_box.setEnabled(True)
            self.right_temp_box.setEnabled(True)
            self.left_mass_box.setEnabled(True)
            self.right_mass_box.setEnabled(True)
            self.left_heat_cap_box.setEnabled(True)
            self.right_heat_cap_box.setEnabled(True)
            self.conductivity_box.setEnabled(True)

    def timer_method(self):
        sigma = self.conductivity_box.value()
        t1 = self.body1.temperature
        t2 = self.body2.temperature

        rate1 = sigma * (t2 - t1)
        rate2 = sigma * (t1 - t2)

        dq1 = rate1 * self.dt
        dq2 = rate2 * self.dt

        new_t1 = self.body1.add_heat(dq1)
        new_t2 = self.body2.add_heat(dq2)

        self.current_time = self.current_time + self.dt
        self.time_history.append(self.current_time)
        self.body1_temp_history.append(new_t1)
        self.body2_temp_history.append(new_t2)

        self.left_slider.setValue(int(round(new_t1)))
        self.left_temp_box.setValue(new_t1)
        red1 = int((new_t1 / 200) * 255)
        self.left_body_box.setStyleSheet(f"background-color: rgb({red1}, 0, 0);")

        self.right_slider.setValue(int(round(new_t2)))
        self.right_temp_box.setValue(new_t2)
        red2 = int((new_t2 / 200) * 255)
        self.right_body_box.setStyleSheet(f"background-color: rgb({red2}, 0, 0);")
        self.heat_flow_phase = (self.heat_flow_phase + 1) % 100
        self.update_bar_animation(new_t1, new_t2, True)
        
        if self.auto_stop_checkbox.isChecked() and abs(t1 - t2) < 0.1:
            self.start_button.setChecked(False)
            self.start_stop_button_method(False)

    def left_temp_box_changed(self, value):
        self.left_slider.blockSignals(True)
        self.left_slider.setValue(int(round(value)))
        self.left_slider.blockSignals(False)
        red = int((value / 200) * 255)
        self.left_body_box.setStyleSheet(f"background-color: rgb({red}, 0, 0);")

    def right_temp_box_changed(self, value):
        self.right_slider.blockSignals(True)
        self.right_slider.setValue(int(round(value)))
        self.right_slider.blockSignals(False)
        red = int((value / 200) * 255)
        self.right_body_box.setStyleSheet(f"background-color: rgb({red}, 0, 0);")

    def open_conductor_window(self):
        if self.conductor_window is None:
            self.conductor_window = ConductorWindow(self)
        self.conductor_window.show()

if __name__ == "__main__":
    app = QApplication([])
    window = HeatTransfer()
    window.show()
    app.exec()