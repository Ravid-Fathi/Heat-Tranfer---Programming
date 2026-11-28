from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QTableWidget,
    QTableWidgetItem,
    QPushButton,
)


class ConductorWindow(QWidget):
    def __init__(self, main_window=None):
        super().__init__()
        self.main_window = main_window
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Conductor Materials")
        self.resize(330, 360)

        self.materials = [
            ["Silver", 4.29],
            ["Copper", 4.01],
            ["Gold", 3.18],
            ["Aluminium", 2.37],
            ["Brass", 1.09],
            ["Iron", 0.80],
            ["Carbon Steel", 0.50],
            ["Lead", 0.35],
            ["Stainless Steel", 0.16],
            ["Glass", 0.01],
        ]

        layout = QVBoxLayout()

        self.table = QTableWidget(len(self.materials), 2)
        self.table.setHorizontalHeaderLabels(["Material", "Conductivity [J/s°C]"])

        for row in range(len(self.materials)):
            self.table.setItem(row, 0, QTableWidgetItem(self.materials[row][0]))
            self.table.setItem(row, 1, QTableWidgetItem(str(self.materials[row][1])))
        self.table.resizeColumnsToContents()

        self.select_button = QPushButton("Select")

        layout.addWidget(self.table)
        layout.addWidget(self.select_button)
        self.setLayout(layout)

        self.select_button.clicked.connect(self.select_material)

    def select_material(self):
        row = self.table.currentRow()
        if row >= 0 and self.main_window is not None:
            value = self.materials[row][1]
            self.main_window.conductivity_box.setValue(value)
            self.close()
            
if __name__ == "__main__":
    app = QApplication([])
    window = ConductorWindow()
    window.show()
    app.exec()