import sys
from pathlib import Path
import subprocess
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QGridLayout, QPushButton, QDialog,
    QVBoxLayout, QTextBrowser
)
from PyQt5.QtCore import Qt
from rich import print
from paths import IMG_DIR

class RichTextWindow(QDialog):
    def __init__(self, title, html, parent=None):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.resize(500, 400)

        layout = QVBoxLayout(self)

        browser = QTextBrowser()
        browser.setOpenExternalLinks(True)
        browser.setHtml(html)
        layout.addWidget(browser)

        btn = QPushButton("关闭")
        btn.clicked.connect(self.accept)
        layout.addWidget(btn)
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("jhm>一元一次方程")
        self.resize(800, 600)

        central = QWidget()
        self.setCentralWidget(central)

        layout = QGridLayout(central)
        layout.setSpacing(10)  # 同时控制 hgap 和 vgap
        layout.setContentsMargins(10, 10, 10, 10)

        buttons = [
            ["从算式到方程", "解一元一次方程"],
            ["实际问题与一元一次方程", "一元一次方程计算器"]
        ]

        for r, row in enumerate(buttons):
            for c, text in enumerate(row):
                btn = QPushButton(text)
                btn.setMinimumHeight(285)
                btn.clicked.connect(self.on_click)
                layout.addWidget(btn, r, c)

        self.center()

    def center(self):
        qr = self.frameGeometry()
        cp = QApplication.desktop().availableGeometry().center()
        qr.moveCenter(cp)
        self.move(qr.topLeft())

    def on_click(self):
        btn = self.sender()
        label = btn.text().replace("\n", "")
        print(f"[[green]INFO [/green]] clicked: `{label}`")
        if label=="从算式到方程":
            html = f"""
                <h2>1. 什么是方程? </h2>
                <p>含有未知数的等式叫作方程。</p>
                <h2>2. 什么是一元一次方程? </h2>
                <p>只含有一个未知数 (元) , 未知数的次数都是1, 等号两边都是整式, 这样的方程叫作一元一次方程。</p>
                <h2>3. 什么是方程的解? </h2>
                <p>使方程中等号左右两边相等的未知数的值就是方程的解。</p>
                <h2>4. 什么是解方程? </h2>
                <p>解方程就是求出使方程中等号左右两边相等的未知数的值。</p>
                <h2>5. 什么是等式的性质? </h2>
                <p>性质1: 等式两边加 (或减) 同一个数 (或式子) , 结果仍相等。如果a=b, 那么a±c=b±c。</p>
                <p>性质2: 等式两边乘同一个数, 或除以同一个不为0的数, 结果仍相等。如果a=b, 那么ac=bc; 如果a=b (c≠0) , 那么<img src="{IMG_DIR}/lineareq-picture1.png" alt="🖼️" style="vertical-align:middle;width:16px;height:16px;">。</p>
            """
            win = RichTextWindow(title="jhm>一元一次方程>从算式到方程", html=html, parent=self)
            win.exec_()
        elif label=="解一元一次方程":
            html = f"""
                <h2>1, 什么是移项? </h2>
                <p>把等式一边的某项变号后移到另一边, 叫移项。</p>
                <h2>2. 怎样解一元一次方程? </h2>
                <img src="{IMG_DIR}/lineareq-picture2.png" alt="🖼️" width="450">
            """
            win = RichTextWindow(title="jhm>一元一次方程>解一元一次方程", html=html, parent=self)
            win.exec_()
        elif label=="实际问题与一元一次方程":
            html = f"""
                <h2>1. 列方程解应用题的一般步骤是什么</h2>
                <p>(1)审: 审题, 分析题目中已知什么, 求什么, 明确各数量之间的关系; </p>
                <p>(2)设: 用x来表示题目中的一个未知数, 用含x的整式来表示其他的未知数; </p>
                <p>(3)列: 根据题目中的等量关系列出方程; </p>
                <p>(4)解: 解方程, 求出未知数的值; </p>
                <p>(5)检: 检验方程的解是否符合问题的实际意义; </p>
                <p>(6)答: 写出答语。</p>
                <h2>2. 列方程解决实际问题的思想是什么? </h2>
                <img src="{IMG_DIR}/lineareq-picture3.png" alt="🖼️" width="450">
                <h2>3. 一元一次方程有哪些实际应用? </h2>
                <h3>(1)等积变换问题</h3>
                <p>形变积不变, 即物体的形状改变了, 但是所占体积不变, 利用体积相等列式即可。同样地, 等长变换问题, 根据长度不变列式。</p>
                <h3>(2)比例分配问题</h3>
                <p>此类问题的常用解法是将其中的一份设为x, 然后根据等量关系列方程求解。</p>
                <h3>(3)数字问题</h3>
                <p>要搞清楚数的表示方法: 一个三位数的百位数字为a, 十位数字是b, 个位数字为c (其中a, b, c均为整数, 且1≤a≤9, 0≤b≤9, 0≤c≤9) , 则这个三位数表示为100a+10b+c。</p>
                <h3>(4)行程问题</h3>
                <p>常用等量关系: <img src="{IMG_DIR}/lineareq-picture4.png" alt="🖼️" style="vertical-align:middle;width:16px;height:16px;"></p>
                <p>相遇问题: 甲走的路程+乙走的路程=两地之间的距离。</p>
                <p>追及问题: 同地不同时出发, 前者走的路程=追者走的路程; 同时不同地出发, 前者走的路程+两者相距距离=追者走的路程。</p>
                <h3>(5)利润问题</h3>
                <p>常见数量关系: <img src="{IMG_DIR}/lineareq-picture5.png" alt="🖼️" style="vertical-align:middle;width:16px;height:16px;">打几折就是按原价的百分之几十出售。</p>
                <h3>(6)工程问题</h3>
                <p>工作量=工作效率×工作时间, 工作总量=各部分工作量的和。</p>
                <h3>(7)储蓄问题</h3>
                <p>利息=本金×利率×期数, 本息和=本金+利息=本金+本金×利率×期数。</p>
                <h3>(8)配套问题</h3>
                <p>配套物品之间具有的数量关系可以作为列方程的依据。</p>
                <p>  例如: 每m件A可与n件B配成一套, 若A、B总数刚好配套，则存在等量关系: <img src="{IMG_DIR}/lineareq-picture6.png" alt="🖼️" style="vertical-align:middle;width:16px;height:16px;"></p>
            """
            win = RichTextWindow(title="jhm>一元一次方程>实际问题与一元一次方程", html=html, parent=self)
            win.exec_()
        elif label=="一元一次方程计算器":
            from .Calculator import Calculator
            self.calculator_window = Calculator()
            self.calculator_window.show()
