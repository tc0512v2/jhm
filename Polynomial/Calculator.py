from PyQt5.QtWidgets import (QApplication, QWidget, QLineEdit,
                             QVBoxLayout, QPushButton, QMessageBox)
import ast
import sys
from sympy import sympify, Rational, simplify, Symbol, Abs, Integer
from sympy.parsing.sympy_parser import (parse_expr, standard_transformations,
                                        implicit_multiplication_application)

TRANSFORMATIONS = standard_transformations + (implicit_multiplication_application,)


def eval_poly(expr):
    """把表达式解析成 sympy 表达式（字母保留为符号）。"""
    # 允许 abs(...) -> Abs(...)
    # sympify 默认不认识 abs，转换为 Abs
    expr_for_parse = expr
    # 先做一个简单的名字替换：abs -> Abs（只在函数调用位置）
    import re
    expr_for_parse = re.sub(r'\babs\s*\(', 'Abs(', expr_for_parse)
    result = parse_expr(expr_for_parse, transformations=TRANSFORMATIONS,
                        local_dict={'Abs': Abs}, evaluate=True)
    return result


def simplify_expr(expr):
    return simplify(expr)


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("jhm>整式的加减>整式加减计算器")
        self.resize(360, 130)

        layout = QVBoxLayout(self)

        self.edit = QLineEdit()
        self.edit.setPlaceholderText("请输入整式，如 2*x + 3*x - 1 + abs(x)")
        self.edit.setEchoMode(QLineEdit.Normal)
        self.edit.setMaxLength(200)
        layout.addWidget(self.edit)

        self.btn = QPushButton("计算")
        self.btn.clicked.connect(self.on_submit)
        layout.addWidget(self.btn)

        self.edit.returnPressed.connect(self.on_submit)

    def on_submit(self):
        text = self.edit.text().strip()

        if not text:
            QMessageBox.warning(self, "提示", "表达式不能为空！")
            return

        try:
            result = eval_poly(text)
            result = simplify_expr(result)
        except ZeroDivisionError:
            QMessageBox.warning(self, "计算错误", "除零错误")
            return
        except SyntaxError:
            QMessageBox.warning(self, "计算错误", "表达式语法有误")
            return
        except Exception as e:
            QMessageBox.warning(self, "计算错误", f"无法计算：{e}")
            return

        # 结果展示
        res_str = str(result)

        # 如果是纯数字，给出分数/小数形式（用 Rational 保持精度）
        extra = ""
        try:
            if result.is_number:
                r = Rational(result)
                if r.q != 1:
                    extra = f"<br>分数形式: {r.p}/{r.q}"
                extra += f"<br>小数形式: {float(result)}"
        except Exception:
            pass

        msg = (f"结果: {res_str}{extra}")
        QMessageBox.information(self, "计算结果", msg)

"""
if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = MainWindow()
    w.show()
    sys.exit(app.exec_())
"""
