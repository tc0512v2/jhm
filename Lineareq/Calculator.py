import sys
from fractions import Fraction
from PyQt5.QtWidgets import (QApplication, QWidget, QFormLayout,
                             QLineEdit, QPushButton, QLabel, QVBoxLayout)
class Calculator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("jhm>一元一次方程>一元一次方程计算器")
        self.resize(300, 150)

        # 主布局：表单 + 按钮 + 结果
        main_layout = QVBoxLayout(self)

        # 表单布局：标签 + 输入框
        form = QFormLayout()

        self.edit1 = QLineEdit()
        self.edit1.setPlaceholderText("请输入一次项a")

        self.edit2 = QLineEdit()
        self.edit2.setPlaceholderText("请输入常数项b")

        form.addRow("一次项a:", self.edit1)
        form.addRow("常数项b:", self.edit2)

        main_layout.addLayout(form)

        # 按钮
        self.btn = QPushButton("计算")
        self.btn.clicked.connect(self.on_click)
        main_layout.addWidget(self.btn)

        # 结果显示
        self.label = QLabel("")
        main_layout.addWidget(self.label)

    def on_click(self):
        a = Fraction(self.edit1.text())
        b = Fraction(self.edit2.text())

        if not a or not b:
            self.label.setText("一次项和常数项不能为空")
            return

        self.label.setText(f"方程的解: {-b/a}")
