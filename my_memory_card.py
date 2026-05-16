from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QApplication, QWidget, QPushButton, QLabel,QVBoxLayout, QHBoxLayout, QRadioButton, QGroupBox, QButtonGroup)
from random import shuffle

App = QApplication([])
Window = QWidget()
Window.setWindowTitle('QUIZ')
Window.setFixedSize(300,150)

Question = QLabel('Insert Question')
Button = QPushButton('ANSWER')
Radio1 = QRadioButton('Option 1')
Radio2 = QRadioButton('Option 2')
Radio3 = QRadioButton('Option 3')
Radio4 = QRadioButton('Option 4')
RadioGroup = QGroupBox('Choose one of the following options')
Result = QLabel('TRUE/FALSE')
Answer = QLabel('Insert answer')
AnswerGroup = QGroupBox('The answer is..')

RadioButtonGroup = QButtonGroup()
RadioButtonGroup.addButton(Radio1)
RadioButtonGroup.addButton(Radio2)
RadioButtonGroup.addButton(Radio3)
RadioButtonGroup.addButton(Radio4)

v1Group = QVBoxLayout()
v1Group.addWidget(Radio1)
v1Group.addWidget(Radio2)
v2Group = QVBoxLayout()
v2Group.addWidget(Radio3)
v2Group.addWidget(Radio4)
hGroup = QHBoxLayout()
hGroup.addLayout(v1Group)
hGroup.addLayout(v2Group)
RadioGroup.setLayout(hGroup)

vResult = QVBoxLayout()
vResult.addWidget(Result)
vResult.addWidget(Answer)
AnswerGroup.setLayout(vResult)

RadioGroup.show()
AnswerGroup.hide()

v_main = QVBoxLayout()
v_main.addWidget(Question)
v_main.addWidget(RadioGroup)
v_main.addWidget(AnswerGroup)
v_main.addWidget(Button)
Window.setLayout(v_main)

class question():
    def __init__(self, q, right, wrong1, wrong2, wrong3):
        self.q = q
        self.right = right
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3

q1 = question('What are you?', 'A soul', 'A human', 'A cat', 'A dog')
q2 = question('What is your age?', '???', '0', 'Infinity', 'Old enough')
q3 = question('What is your gender?', 'Nothing', 'Everything', 'Male', 'Female')
q4 = question('Where are you from?', 'Nowhere', 'Everywhere', 'Earth', 'Space')

Question_List = list()
Question_List.append(q1)
Question_List.append(q2)
Question_List.append(q3)
Question_List.append(q4)

Window.current_q = -1
def Next():
    Window.current_q += 1
    if Window.current_q >= len(Question_List):
        Window.current_q = 0
    ask(Question_List[Window.current_q])

Option_List = [Radio1, Radio2, Radio3, Radio4]

def ask(pertanyaan):
    shuffle(Option_List)
    Option_List[0].setText(pertanyaan.right)
    Option_List[1].setText(pertanyaan.wrong1)
    Option_List[2].setText(pertanyaan.wrong2)
    Option_List[3].setText(pertanyaan.wrong3)
    Question.setText(pertanyaan.q)
    Answer.setText(pertanyaan.right)
    show_question()

def check_answer():
    if Option_List[0].isChecked():
        Result.setText('CORRECT')
    else:
        Result.setText('INCORRECT')
    show_result()

def show_question():
    AnswerGroup.hide()
    RadioGroup.show()
    Button.setText("ANSWER")

    RadioButtonGroup.setExclusive(False)
    Radio1.setChecked(False)
    Radio2.setChecked(False)
    Radio3.setChecked(False)
    Radio4.setChecked(False)
    RadioButtonGroup.setExclusive(True)

def show_result():
    RadioGroup.hide()
    AnswerGroup.show()
    Button.setText('NEXT QUESTION')

def test():
    if Button.text() == 'ANSWER':
        check_answer()
    else:
        Next()

# ask(q1)
Next()
# Button.clicked.connect(show_result)
Button.clicked.connect(test)

Window.show()
App.exec_()