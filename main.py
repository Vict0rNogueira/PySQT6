from PyQt6 import QtWidgets

app = QtWidgets.QApplication([])

window = QtWidgets.QWidget()

window.resize(900,500)

window.setMinimumSize(500, 500)

window.setMaximumSize(1000, 1000)



input_label = QtWidgets.QLabel("Digite seu nome",window)

input_label2 = QtWidgets.QLabel("Digite sua linguagem",window)

input_label3 =QtWidgets.QLabel("Digite sua cidade",window)

input_label.move(10,10)

input_label2.move(200,10)

input_label3.move(400,10)


input_text = QtWidgets.QLineEdit(window)

input_text2 = QtWidgets.QLineEdit(window)

input_text3 = QtWidgets.QLineEdit(window)

input_text.move(10,30)

input_text2.move(200,30)

input_text3.move(400,30)

users = []

linguagem = []


combobox =QtWidgets.QComboBox(window)

combobox.move(200,200)

combobox.addItems([
    "Python",
    "C++",
    "C#",
    "JavaScript",
    "Java"
])



table= QtWidgets.QTableWidget(window)
table.setColumnCount(2)
table.setRowCount(2)
table.setHorizontalHeaderLabels(["nome","linguagem"])
table.move(300,300)




def onClick():
    texto = input_text.text()
    novo_user = {
        "name": texto
    }
    users.append(novo_user)
    table.setItem(0,0,QtWidgets.QTableWidgetItem(f"{users[0]["name"]}"))
    
    print(users)

    
def onClick2():
    texto2 = input_text2.text()
    nova_linguagem = {
        "linguagem": texto2
    }
    linguagem.append(nova_linguagem)
    table.setItem(0,1,QtWidgets.QTableWidgetItem(f"{linguagem[0]["linguagem"]}"))
    
    print(linguagem)
    
def onClick3():
    texto3 =input_text3.text()
    print(texto3)

button = QtWidgets.QPushButton("Enviar", window)
button.clicked.connect(onClick)
button.move(10,60)

button2 = QtWidgets.QPushButton("Enviar", window)
button2.clicked.connect(onClick2)
button2.move(200,60)

button3 = QtWidgets.QPushButton("Enviar", window)
button3.clicked.connect(onClick3)
button3.move(400,60)

table.setItem(1,0,QtWidgets.QTableWidgetItem("Fulano"))
table.setItem(1,1,QtWidgets.QTableWidgetItem("Java"))

window.show()
app.exec()