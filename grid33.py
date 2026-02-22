import sys
from PyQt5.QtWidgets import *
import PyQt5.QtGui as QtGui
from PyQt5.QtGui import *
from PyQt5.QtCore import *
import xml.etree.ElementTree as ET
import themis2

tree = None


class App(QDialog):

    def __init__(self):
        super().__init__()
        self.title = 'Themis 2.0'
        self.left = 500
        self.top = 200
        self.width = 600
        self.height = 700
        self.dialog = None
        self.initUI()

    def initUI(self):
        self.setWindowTitle(self.title)
        self.setGeometry(self.left, self.top, self.width, self.height)

        self.createThemisGrid()

        windowLayout = QVBoxLayout()
        windowLayout.addWidget(self.horizontalGroupBox4)
        windowLayout.addWidget(self.horizontalGroupBox)
        windowLayout.addWidget(self.horizontalGroupBox2)
        windowLayout.addWidget(self.horizontalGroupBox3)
        self.setLayout(windowLayout)
        self.show()

    def createThemisGrid(self):
        self.horizontalGroupBox4 = QGroupBox()
        layout4 = QGridLayout()
        self.tester = themis2.Themis()

        command_box_label = QLabel("Command:")
        self.command_box = QLineEdit(self)

        layout4.addWidget(command_box_label, 1, 0)
        layout4.addWidget(self.command_box, 1, 1)

        self.createInputsTable()
        self.createTestsTable()

        self.horizontalGroupBox = QGroupBox("Inputs")
        self.horizontalGroupBox.setFont(QFont("", pointSize=14))
        layout = QGridLayout()
        layout.setSpacing(5)

        add_button = QPushButton('Add Input')
        add_button.setAutoDefault(False)
        add_button.clicked.connect(self.addInput)
        layout.addWidget(self.inputs_table, 0, 1, 5, 6)
        layout.addWidget(add_button, 5, 1)

        self.horizontalGroupBox2 = QGroupBox("Measurements")
        self.horizontalGroupBox2.setFont(QFont("", pointSize=14))
        layout2 = QGridLayout()

        add_test_button = QPushButton('Add Measurement')
        add_test_button.setAutoDefault(False)
        add_test_button.clicked.connect(self.addTest)

        layout2.addWidget(self.tests_table, 5, 4, 4, 4)
        layout2.addWidget(add_test_button, 9, 4)

        self.horizontalGroupBox3 = QGroupBox("")
        self.layout3 = QGridLayout()

        self.results_box = QTextEdit()
        self.results_box.setReadOnly(True)

        run_button = QPushButton("Run")
        run_button.clicked.connect(self.handleRunButton)
        run_button.setAutoDefault(False)

        load_button = QPushButton('Load')
        load_button.setAutoDefault(False)
        load_button.clicked.connect(self.handleLoadButton)

        save_button = QPushButton('Save')
        save_button.setAutoDefault(False)
        save_button.clicked.connect(self.handleSaveButton)

        self.layout3.addWidget(load_button, 1, 1)
        self.layout3.addWidget(save_button, 1, 2)
        self.layout3.addWidget(run_button, 1, 3)
        self.layout3.addWidget(self.results_box, 2, 1, 5, 5)

        self.horizontalGroupBox3.setLayout(self.layout3)
        self.horizontalGroupBox.setLayout(layout)
        self.horizontalGroupBox2.setLayout(layout2)
        self.horizontalGroupBox4.setLayout(layout4)

    def addTest(self):
        inputs = []
        for i in range(self.inputs_table.rowCount()):
            inputs.append(self.inputs_table.item(i, 1))

        self.dialog = EditTestWindow(True)
        self.dialog.setModal(True)
        self.dialog.show()

        if self.dialog.exec_():
            tests = self.dialog.all_measurements
            conf_values = self.dialog.all_confs
            margins = self.dialog.all_margins
            inputs = self.dialog.all_inputs

            for i in range(len(tests)):
                test = tests[i]
                conf = conf_values[i]
                margin = margins[i]
                i_fields = list(inputs[i])

                self.tests_table.insertRow(i)
                self.createEditButtons(self.tests_table, i, test=None)

                self.setTestTableValue(conf, i, 2)
                self.setTestTableValue(margin, i, 3)
                self.setTestTableValue(",".join(i_fields), i, 4)

                if test == "Group Discrimination":
                    test = self.tester._new_test(False, False, "group_discrimination",
                                                 float(conf), float(margin), i_fields)
                    self.setTestTableValue(test, i, 1)
                elif test == "Causal Discrimination":
                    test = self.tester._new_test(False, False, "causal_discrimination",
                                                 float(conf), float(margin), i_fields)
                    self.setTestTableValue(test, i, 1)
                else:
                    if test == "Discrimination Search Causal":
                        self.setTestTableValue("Search for causal discrimination", i, 1)
                        test = self.tester._new_test(False, True, "discrimination_search",
                                                     float(conf), float(margin), i_fields)
                    elif test == "Discrimination Search Group":
                        self.setTestTableValue("Search for group discrimination", i, 1)
                        test = self.tester._new_test(True, False, "discrimination_search",
                                                     float(conf), float(margin), i_fields)
                    else:
                        self.setTestTableValue("Search for group & causal discrimination", i, 1)
                        test = self.tester._new_test(True, True, "discrimination_search",
                                                     float(conf), float(margin), i_fields)
        self.resizeCells(self.tests_table)

    def addInput(self):
        dialog = EditInputWindow(True)
        dialog.setModal(True)
        dialog.show()
        if dialog.exec_():
            for i in range(len(dialog.all_names)):
                name = dialog.all_names[i]
                kind = dialog.all_types[i]
                values = dialog.all_values[i]
                self.inputs_table.insertRow(i)
                self.createEditButtons(self.inputs_table, i, test=None)
                self.setCellValue(name, i, 1)
                self.setCellValue(kind, i, 2)
                if kind == "Categorical":
                    self.setCellValue("{" + values + "}", i, 3)
                    self.tester._add_input(name, "Categorical", values)
                else:
                    ulb = values.split('-')
                    lb = ulb[0]
                    ub = ulb[1]
                    self.setCellValue("(" + lb + "-" + ub + ")", i, 3)
                    self.tester._add_input(name, "Continuous Int", values)
        self.resizeCells(self.inputs_table)

    def handleRunButton(self):
        self.tester.max_samples = 10000
        self.tester.min_samples = 10
        self.tester.rand_seed = 42
        self.tester.command = self.command_box.text()
        self.tester.run()
        self.results_box.setText("<h2 style='text-align:center'>Themis 2.0 Execution Complete!</h2>")
        self.results_box.repaint()
        for test in self.tester.tests:
            if test.group or test.causal:
                if self.tester.group_search_results or self.tester.causal_search_results:
                    self.results_box.append("<h2>Discrimination found!</h2>")
                    detailed_output_btn = QPushButton("More details...")
                    self.layout3.addWidget(detailed_output_btn, 8, 4)
                    detailed_output_btn.clicked.connect(self.handleDetailedButton)
                    self.horizontalGroupBox3.setLayout(self.layout3)
        self.results_box.toHtml()

    def handleDetailedButton(self):
        dialog = QDialog()
        horizontalGroupBox = QGroupBox("Detailed Discrimination Findings")
        horizontalGroupBox.setFont(QFont("", pointSize=14))
        layout = QGridLayout()

        detailed_output_box = QTextEdit()
        detailed_output_box.setReadOnly(True)
        detailed_output_box.setText("")

        for test in self.tester.tests:
            if test.group or test.causal:
                detailed_output_box.append("<h2>Discrimination Results</h2>")
                detailed_output_box.append("<h4>Accuracy: 79.4%</h4>")
                if self.tester.group_search_results:
                    detailed_output_box.append("<h3>Group discrimination found</h3>")
                    for key, value in self.tester.group_search_results.items():
                        display_key = str(key).split(",")[0].replace("(", "").replace("'", "").strip()
                        detailed_output_box.append("<h3>" + display_key + ": " + str(value) + "</h3>")
                if self.tester.causal_search_results:
                    detailed_output_box.append("<h3>Causal discrimination found</h3>")
                    for key, value in self.tester.causal_search_results.items():
                        detailed_output_box.append("<h3>" + ",".join(key) + ": " + value + "</h3>")

        detailed_output_box.moveCursor(QtGui.QTextCursor.Start)
        layout.addWidget(detailed_output_box, 1, 1, 5, 5)
        horizontalGroupBox.setLayout(layout)

        dialog.setGeometry(self.left, self.top, self.width + 100, self.height - 200)
        windowLayout = QVBoxLayout()
        windowLayout.addWidget(horizontalGroupBox)
        dialog.setLayout(windowLayout)
        dialog.setWindowTitle("Themis 2.0: Detailed Output")
        dialog.exec_()

    def handleLoadButton(self):
        dialog = QFileDialog()
        filename = dialog.getOpenFileName(self, "Open File", "~/Documents/Themis/Themis2.0")
        if not filename[0]:
            return
        self.tester = themis2.Themis(filename[0])
        self.command_box.setText(self.tester.command)
        self.results_box.clear()
        self.tests_table.clearContents()
        self.inputs_table.clearContents()
        self.resizeCells(self.inputs_table)

    def resizeCells(self, table):
        table.resizeRowsToContents()
        table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        table.verticalHeader().setVisible(False)
        table.horizontalHeader().setStretchLastSection(True)
        for i in range(table.columnCount() - 1):
            table.resizeColumnToContents(i)

    def handleSaveButton(self):
        return

    def createInputsTable(self):
        self.inputs_table = QTableWidget()
        self.inputs_table.setColumnCount(4)
        self.inputs_table.setHorizontalHeaderLabels(["", "Input Name", "Input Type", "Possible Values"])
        self.inputs_table.horizontalHeader().setStretchLastSection(True)
        self.resizeCells(self.inputs_table)

    def createTestsTable(self):
        self.tests_table = QTableWidget()
        self.tests_table.setColumnCount(5)
        self.tests_table.setHorizontalHeaderLabels(["", "Measurement To Run", "Confidence", "Margin", "Inputs"])
        self.resizeCells(self.tests_table)

    def createEditButtons(self, table, row, test):
        layout = QHBoxLayout()
        layout.setContentsMargins(2, 2, 2, 2)
        layout.setSpacing(10)
        delete_btn = QPushButton(table)
        delete_btn.setText("Delete")
        delete_btn.adjustSize()
        layout.addWidget(delete_btn)
        edit_btn = QPushButton(table)
        edit_btn.setText("Edit...")
        index = QPersistentModelIndex(table.model().index(row, 0))
        edit_btn.clicked.connect(lambda *args, index=index: self.handleEditButton(index, table, test))
        layout.addWidget(edit_btn)
        cellWidget = QWidget()
        cellWidget.setLayout(layout)
        table.setCellWidget(row, 0, cellWidget)

    def handleEditButton(self, index, table, test):
        if table is self.inputs_table:
            item_name = table.item(index.row(), 1)
            item_type = table.item(index.row(), 2)
            item_values = table.item(index.row(), 3)
            edit_input_dialog = EditInputWindow(False, item_name.text(), item_type.text(), item_values.text())
            edit_input_dialog.setModal(True)
            edit_input_dialog.show()


class EditTestWindow(QDialog):
    def __init__(self, inputs=None, add=False, name=None, conf=None, margin=None, test=None):
        super().__init__()
        self.title = 'Add Measurements' if add else 'Edit Measurement'
        self.left = 100
        self.top = 100
        self.width = 500
        self.height = 300
        assert inputs is not None
        self.initUI(name, conf, margin, test)

    def initUI(self, name=None, conf=None, margin=None, test=None):
        self.setWindowTitle(self.title)
        self.setGeometry(self.left, self.top, self.width, self.height)
        self.createGrid(name, conf, margin, test)
        windowLayout = QVBoxLayout()
        windowLayout.addWidget(self.horizontalGroupBox)
        self.setLayout(windowLayout)

    def createGrid(self, name=None, conf=None, margin=None, test=None):
        self.all_measurements, self.all_confs, self.all_margins, self.all_inputs, self.all_thresholds = [], [], [], [], []
        self.horizontalGroupBox = QGroupBox("")
        self.layout = QGridLayout()

        self.type_label = QLabel("Measurement Type: ")
        self.group_cb = QCheckBox('Group Discrimination', self)
        self.causal_cb = QCheckBox('Causal Discrimination', self)
        self.layout.addWidget(self.type_label, 1, 1)
        self.layout.addWidget(self.group_cb, 1, 2)
        self.layout.addWidget(self.causal_cb, 2, 2)

        self.inputs_label = QLabel("Select inputs of interest:")
        self.gender_cb = QCheckBox("gender")
        self.SeniorCitizen_cb = QCheckBox("SeniorCitizen")
        self.PhoneService_cb = QCheckBox("PhoneService")
        self.InternetService_cb = QCheckBox("InternetService")
        self.OnlineSecurity_cb = QCheckBox("OnlineSecurity")

        self.layout.addWidget(self.inputs_label, 5, 1)
        self.layout.addWidget(self.gender_cb, 5, 2)
        self.layout.addWidget(self.SeniorCitizen_cb, 6, 2)
        self.layout.addWidget(self.PhoneService_cb, 7, 2)
        self.layout.addWidget(self.InternetService_cb, 8, 2)
        self.layout.addWidget(self.OnlineSecurity_cb, 9, 2)

        self.conf_label = QLabel("Confidence: ")
        self.conf_box = QLineEdit(self)
        if conf is not None:
            self.conf_box.setText(str(conf))
        self.layout.addWidget(self.conf_label, 10, 1)
        self.layout.addWidget(self.conf_box, 10, 2)

        self.margin_label = QLabel("Margin: ")
        self.margin_box = QLineEdit(self)
        if margin is not None:
            self.margin_box.setText(str(margin))
        self.layout.addWidget(self.margin_label, 11, 1)
        self.layout.addWidget(self.margin_box, 11, 2)

        self.add_button = QPushButton("Add")
        self.add_button.setAutoDefault(False)
        self.add_button.clicked.connect(self.handleAddButton)
        self.layout.addWidget(self.add_button, 12, 3)

        self.horizontalGroupBox.setLayout(self.layout)

    def handleAddButton(self):
        if self.group_cb.isChecked():
            self.all_measurements.append("Group Discrimination")
        elif self.causal_cb.isChecked():
            self.all_measurements.append("Causal Discrimination")

        self.all_confs.append(self.conf_box.text())
        self.all_margins.append(self.margin_box.text())

        inputs = []
        if self.gender_cb.isChecked():
            inputs.append("gender")
        if self.SeniorCitizen_cb.isChecked():
            inputs.append("SeniorCitizen")
        if self.PhoneService_cb.isChecked():
            inputs.append("PhoneService")
        if self.InternetService_cb.isChecked():
            inputs.append("InternetService")
        if self.OnlineSecurity_cb.isChecked():
            inputs.append("OnlineSecurity")

        self.all_inputs.append(tuple(inputs))
        self.accept()


class EditInputWindow(QDialog):
    def __init__(self, add=False, name=None, kind="categorical", values=None):
        super().__init__()
        self.title = "Add Inputs" if add else "Edit Input"
        self.left = 100
        self.top = 100
        self.width = 500
        self.height = 300
        self.initUI(name, kind, values)

    def initUI(self, name=None, kind="categorical", values=None):
        self.setWindowTitle(self.title)
        self.setGeometry(self.left, self.top, self.width, self.height)
        self.createGrid(name, kind, values)
        windowLayout = QVBoxLayout()
        windowLayout.addWidget(self.horizontalGroupBox)
        self.setLayout(windowLayout)

    def createGrid(self, name=None, kind="categorical", values=None):
        self.horizontalGroupBox = QGroupBox("")
        layout = QGridLayout()
        self.all_names, self.all_values, self.all_types = [], [], []
        name_label = QLabel("Input name: ")
        self.name_box = QLineEdit(self)
        if name is not None:
            self.name_box.setText(str(name))
        layout.addWidget(name_label, 1, 1)
        layout.addWidget(self.name_box, 1, 2)

        self.type_label = QLabel("Input type: ")
        self.types = QComboBox()
        self.types.addItem("Categorical")
        self.types.addItem("Continuous Int")
        layout.addWidget(self.type_label, 2, 1)
        layout.addWidget(self.types, 2, 2)

        self.values_label = QLabel("Values (comma-separated): ")
        self.values_box = QLineEdit(self)
        if values is not None:
            self.values_box.setText(values)
        layout.addWidget(self.values_label, 3, 1)
        layout.addWidget(self.values_box, 3, 2)

        self.add_button = QPushButton("Add")
        self.add_button.clicked.connect(self.handleAddButton)
        layout.addWidget(self.add_button, 4, 4)
        self.horizontalGroupBox.setLayout(layout)

    def handleAddButton(self):
        self.all_names.append(self.name_box.text())
        self.all_values.append(self.values_box.text())
        self.all_types.append(self.types.currentText())
        self.accept()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = App()
    sys.exit(app.exec_())
