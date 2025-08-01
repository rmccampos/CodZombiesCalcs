import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon


class CalculadoraWWTeminus(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Calculadora da WW Terminus")
        self.setWindowIcon(QIcon("Ico_calc_WW.ico"))  # ou "icone.ico"
        self.setFixedSize(350, 300)
        self.criar_interface()

    def criar_interface(self):
        layout_principal = QVBoxLayout()

        # Entrada de variáveis
        self.input_x = self.criar_entrada("X:")
        self.input_y = self.criar_entrada("Y:")
        self.input_z = self.criar_entrada("Z:")

        layout_principal.addLayout(self.input_x['layout'])
        layout_principal.addLayout(self.input_y['layout'])
        layout_principal.addLayout(self.input_z['layout'])

        # Botão de cálculo
        botao = QPushButton("Calcular")
        botao.setStyleSheet("font-size: 16px; padding: 10px;")
        botao.clicked.connect(self.calcular)
        layout_principal.addWidget(botao)

        # Resultados
        self.resultado1 = QLabel("Equação 1:")
        self.resultado2 = QLabel("Equação 2:")
        self.resultado3 = QLabel("Equação 3:")

        for label in [self.resultado1, self.resultado2, self.resultado3]:
            label.setStyleSheet("font-size: 16px; padding: 5px;")
            layout_principal.addWidget(label)

        self.setLayout(layout_principal)

    def criar_entrada(self, titulo):
        layout = QHBoxLayout()
        label = QLabel(titulo)
        entrada = QLineEdit()
        entrada.setPlaceholderText("Digite um número")
        layout.addWidget(label)
        layout.addWidget(entrada)
        return {"layout": layout, "input": entrada}

    def calcular(self):
        try:
            x = int(self.input_x['input'].text())
            y = int(self.input_y['input'].text())
            z = int(self.input_z['input'].text())


            equacao1 = (2 * x) + 11
            equacao2 = (((2 * z) + y) - 5)
            equacao3 = abs(y + z - x)

            self.resultado1.setText(f"Equação 1: {equacao1}")
            self.resultado2.setText(f"Equação 2: {equacao2}")
            self.resultado3.setText(f"Equação 3: {equacao3}")

        except ValueError:
            self.resultado1.setText("Erro: valores inválidos")
            self.resultado2.setText("-")
            self.resultado3.setText("-")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    janela = CalculadoraWWTeminus()
    janela.show()
    sys.exit(app.exec())