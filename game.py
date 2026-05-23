#Импорты для создания приложения
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtWidgets import *
from PyQt5.QtGui import QPixmap
from PIL import Image, ImageOps, ImageEnhance, ImageFilter
import os
import time
import random


#переменные
money_count = 0
credit_count = 0
money_count_str = str(money_count)
credit_count_str = str(credit_count)
kidneys_sold = 0
lungs_sold = 0
dep_size = 0
IMG1 = None
IMG2 = None
IMG3 = None
check = 1

#pictures = ['7.jpg','diamond.jpeg','apple.jpg','banana.png','pepino.jpg','kivano.jpeg']

#функции
def Slot1():
    global IMG1
    pictures = ['7.jpg','diamond.jpeg','apple.jpg','banana.png','pepino.jpg','kivano.jpeg']
    random_pictures1 = random.randint(0, len(pictures) - 1)
    img1 = QPixmap(pictures[random_pictures1])
    IMG1 = (pictures[random_pictures1])
    img_scaled1 = img1.scaled(150,150,Qt.KeepAspectRatio)
    slot1.setPixmap(img_scaled1)
    slot1.setScaledContents(True)
    slot1.show()
    #time.sleep(1)
def Slot2():
    global IMG2
    pictures = ['7.jpg','diamond.jpeg','apple.jpg','banana.png','pepino.jpg','kivano.jpeg']
    random_pictures2 = random.randint(0, len(pictures) - 1)
    IMG2 = (pictures[random_pictures2])
    img2 = QPixmap(pictures[random_pictures2])
    img_scaled2 = img2.scaled(150,150,Qt.KeepAspectRatio)
    slot2.setPixmap(img_scaled2)
    slot2.setScaledContents(True)
    slot2.show()
    #time.sleep(1)
def Slot3():
    global IMG3
    pictures = ['7.jpg','diamond.jpeg','apple.jpg','banana.png','pepino.jpg','kivano.jpeg']
    random_pictures3 = random.randint(0, len(pictures) - 1)
    IMG3 = (pictures[random_pictures3])
    img3 = QPixmap(pictures[random_pictures3])
    img_scaled3 = img3.scaled(150,150,Qt.KeepAspectRatio)
    slot3.setPixmap(img_scaled3)
    slot3.setScaledContents(True)
    slot3.show()
    #time.sleep(1)

def Kartinki():
    Slot1()
    QTimer.singleShot(1000, Slot1)
    Slot2()
    QTimer.singleShot(1500, Slot2)
    Slot3()
    QTimer.singleShot(2000, Slot3)



def Dep():
    global check
    global money_count
    add_dep()
    if money_count >+ dep_size:
        money_count -= dep_size
        QTimer.singleShot(1000, Kartinki)
        QTimer.singleShot(1500, Kartinki)
        QTimer.singleShot(2000, Kartinki)
        money_count_str = str(money_count)
        money_display.setText(money_count_str)
        check = 0
        #dep.clicked.connect(count_dep)
def count_dep():
    global check
    if check == 0:
        count_win()
        print(IMG1)
        print(IMG2)
        print(IMG3)
        check = 1
        #dep.clicked.connect(Dep)

def add_dep():
    global dep_size
    dep = input_dep.text()
    dep_size = int(dep)

def count_win():
    global IMG1
    global IMG2
    global IMG3
    global money_count
    global dep_size
    if IMG1 == IMG2 and IMG1 == IMG3 and IMG1 == '7.jpg':
        dep_size *= 100
        money_count += dep_size
        money_count_str = str(money_count)
        money_display.setText(money_count_str)
    if IMG1 == IMG2 == IMG3 == 'apple.jpg':
        dep_size *= 5
        money_count += dep_size
        money_count_str = str(money_count)
        money_display.setText(money_count_str)
    elif IMG1 == IMG2 and IMG1 == 'apple.jpg':
        dep_size *= 2
        money_count += dep_size
        money_count_str = str(money_count)
        money_display.setText(money_count_str)
    elif IMG1 == IMG3 and IMG1 == 'apple.jpg':
        dep_size *= 2
        money_count += dep_size
        money_count_str = str(money_count)
        money_display.setText(money_count_str)
    elif IMG2 == IMG3 and IMG2 == 'apple.jpg':
        dep_size *= 2
        money_count += dep_size
        money_count_str = str(money_count)
        money_display.setText(money_count_str)
    if IMG1 == IMG2 == IMG3 == 'banana.png':
        dep_size *= 5
        money_count += dep_size
        money_count_str = str(money_count)
        money_display.setText(money_count_str)
    elif IMG1 == IMG2 and IMG1 == 'banana.png':
        dep_size *= 2
        money_count += dep_size
        money_count_str = str(money_count)
        money_display.setText(money_count_str)
    elif IMG1 == IMG3 and IMG1 == 'banana.png':
        dep_size *= 2
        money_count += dep_size
        money_count_str = str(money_count)
        money_display.setText(money_count_str)
    elif IMG2 == IMG3 and IMG2 == 'banana.png':
        dep_size *= 2
        money_count += dep_size
        money_count_str = str(money_count)
        money_display.setText(money_count_str)
    if IMG1 == IMG2 == IMG3 == 'kivano.jpeg':
        dep_size *= 25
        money_count += dep_size
        money_count_str = str(money_count)
        money_display.setText(money_count_str)
    elif IMG1 == IMG2 and IMG1 == 'kivano.jpeg':
        dep_size *= 10
        money_count += dep_size
        money_count_str = str(money_count)
        money_display.setText(money_count_str)
    elif IMG1 == IMG3 and IMG1 == 'kivano.jpeg':
        dep_size *= 10
        money_count += dep_size
        money_count_str = str(money_count)
        money_display.setText(money_count_str)
    elif IMG2 == IMG3 and IMG2 == 'kivano.jpeg':
        dep_size *= 10
        money_count += dep_size
        money_count_str = str(money_count)
        money_display.setText(money_count_str)
    if IMG1 == IMG2 == IMG3 == 'pepino.jpg':
        dep_size *= 25
        money_count += dep_size
        money_count_str = str(money_count)
        money_display.setText(money_count_str)
    elif IMG1 == IMG2 and IMG1 == 'pepino.jpg':
        dep_size *= 10
        money_count += dep_size
        money_count_str = str(money_count)
        money_display.setText(money_count_str)
    elif IMG1 == IMG3 and IMG1 == 'pepino.jpg':
        dep_size *= 10
        money_count += dep_size
        money_count_str = str(money_count)
        money_display.setText(money_count_str)
    elif IMG2 == IMG3 and IMG2 == 'pepino.jpg':
        dep_size *= 10
        money_count += dep_size
        money_count_str = str(money_count)
        money_display.setText(money_count_str)
    if IMG1 == IMG2 == IMG3 == 'diamond.jpeg':
        dep_size *= 67
        money_count += dep_size
        money_count_str = str(money_count)
        money_display.setText(money_count_str)
    elif IMG1 == IMG2 and IMG1 == 'diamond.jpeg':
        dep_size *= 52
        money_count += dep_size
        money_count_str = str(money_count)
        money_display.setText(money_count_str)
    elif IMG1 == IMG3 and IMG1 == 'diamond.jpeg':
        dep_size *= 52
        money_count += dep_size
        money_count_str = str(money_count)
        money_display.setText(money_count_str)
    elif IMG2 == IMG3 and IMG2 == 'diamond.jpeg':
        dep_size *= 52
        money_count += dep_size
        money_count_str = str(money_count)
        money_display.setText(money_count_str)

def Sell_Kidney():
    kidney_cost = 20000
    global money_count
    global kidneys_sold
    if kidneys_sold == 0:
        money_count += kidney_cost
        money_count_str = str(money_count)
        money_display.setText(money_count_str)
        kidneys_sold += 1
    elif kidneys_sold == 1:
        sell_kidney.setText('У тебя осталась 1 почка, если продашь то умрешь, лудоман <3')
        kidneys_sold += 1
    else:
        sell_kidney.setText('Продать почку')

def Sell_Lung():
    lung_cost = 25000
    global money_count
    global lungs_sold
    if lungs_sold == 0:
        money_count += lung_cost
        money_count_str = str(money_count)
        money_display.setText(money_count_str)
        lungs_sold += 1
    elif lungs_sold == 1:
        sell_lung.setText('У тебя осталось 1 лёгкое, если продашь то умрешь, лудоман <3')
        lungs_sold += 1
    else:
        sell_lung.setText('Продать лёгкое')

def Credit():
    global money_count
    global credit_count
    if credit_count <= 50000:
        money_count += 10000
        credit_count += 15000
        money_count_str = str(money_count)
        credit_count_str = str(credit_count)
        money_display.setText(money_count_str)
        credit_display.setText(credit_count_str)
    else:
        take_credit.setText('Сначала тот кредит выплати')

def Pay_Credit():
    global money_count
    global credit_count
    if money_count > credit_count:
        money_count -= credit_count
        credit_count = 0
        money_count_str = str(money_count)
        credit_count_str = str(credit_count)
        money_display.setText(money_count_str)
        credit_display.setText(credit_count_str)
        take_credit.setText('Кредит')
        pay_credit.setText('Выплатить кредит')
    else:
        pay_credit.setText('Недостаточно денег')

def Cashing():
    global money_count
    global credit_count
    times_clicked = 0
    if credit_count != 0:
        cashing.setText('Кредит выплати')
    elif credit_count == 0 and money_count >= 20:
        money_count -= 10
        money_count_str = str(money_count)
        cashing.setText('Выведено на баланс Илона Маска')
        money_count = 10
        money_count_str = str(money_count)
        money_display.setText(money_count_str)
    else:
        cashing.setText('Вывод')

#Создание приложения и окна
app = QApplication([])
main_window = QWidget()
main_window.setWindowTitle('1xbet')
main_window.resize(900, 500)

#лейауты
MainVLine = QVBoxLayout()
VLine1 = QVBoxLayout()
VLine2 = QVBoxLayout()
Hline1 = QHBoxLayout()
HLine2 = QHBoxLayout()
Hline3 = QHBoxLayout()



#создание кнопок и надписей
dep = QPushButton('Деп')
take_credit = QPushButton('Кредит')
pay_credit = QPushButton('Выплатить кредит')
sell_lung = QPushButton('Продать лёгкое')
sell_kidney = QPushButton('Продать почку')
cashing = QPushButton('Вывод')
money = QLabel('$')
money_display = QLabel(money_count_str)
credit = QLabel('Кредит:')
credit_display = QLabel(credit_count_str)
slot1 = QLabel('1')
slot2 = QLabel('2')
slot3 = QLabel('3')
multipliers = QLabel('Множители')
l_comb777 = QLabel('777 = x100')
l_comb_3_fruits = QLabel('3 фрукта = x5')
l_comb_2_fruits = QLabel('2 фрукта = x2')
l_comb_3_vegies = QLabel('3 овоща = x25')
l_comb_2_vegies = QLabel('2 овоща = x10')
l_comb_3_diamonds = QLabel('3 алмаза = x67')
l_comb_2_diamonds = QLabel('2 алмаза = x52')

dep.setFixedSize(120, 40)

input_dep = QLineEdit()
input_dep.setPlaceholderText('Сколько депнуть?(Обязательно заполнить числом или цифрой)')
check_win = QPushButton('Заявить о выйгрыше')

#создание лейаута и размещение кнопок и надписей

HLine2.addWidget(money)
HLine2.addWidget(money_display)
HLine2.addWidget(credit)
HLine2.addWidget(credit_display)
VLine1.addLayout(HLine2)
VLine1.addWidget(multipliers)
VLine1.addWidget(l_comb777)
VLine1.addWidget(l_comb_3_diamonds)
VLine1.addWidget(l_comb_2_diamonds)
VLine1.addWidget(l_comb_3_vegies)
VLine1.addWidget(l_comb_2_vegies)
VLine1.addWidget(l_comb_3_fruits)
VLine1.addWidget(l_comb_2_fruits)
VLine2.addWidget(take_credit)
VLine2.addWidget(pay_credit)
VLine2.addWidget(sell_kidney)
VLine2.addWidget(sell_lung)
VLine2.addWidget(cashing)
Hline1.addLayout(VLine1)
Hline1.addWidget(slot1)
Hline1.addWidget(slot2)
Hline1.addWidget(slot3)
Hline1.addLayout(VLine2)
MainVLine.addLayout(Hline1)
Hline3.addWidget(dep)
Hline3.addWidget(input_dep)
Hline3.addWidget(check_win)
MainVLine.addLayout(Hline3)

main_window.setLayout(MainVLine)

#подключение кнопок

sell_kidney.clicked.connect(Sell_Kidney)
sell_lung.clicked.connect(Sell_Lung)
take_credit.clicked.connect(Credit)
pay_credit.clicked.connect(Pay_Credit)
cashing.clicked.connect(Cashing)
dep.clicked.connect(Dep)
check_win.clicked.connect(count_dep)

pictures = ['7.jpg','diamond.jpeg','apple.jpg','banana.png','pepino.jpg','kivano.jpeg']
random_pictures1 = random.randint(0, len(pictures) - 1)
random_pictures2 = random.randint(0, len(pictures) - 1)
random_pictures3 = random.randint(0, len(pictures) - 1)

img1 = QPixmap(pictures[random_pictures1])
img_scaled1 = img1.scaled(150,150,Qt.KeepAspectRatio)
slot1.setPixmap(img_scaled1)
slot1.setScaledContents(True)
slot1.show()

img2 = QPixmap(pictures[random_pictures2])
img_scaled2 = img2.scaled(150,150,Qt.KeepAspectRatio)
slot2.setPixmap(img_scaled2)
slot2.setScaledContents(True)
slot2.show()

img3 = QPixmap(pictures[random_pictures3])
img_scaled3 = img3.scaled(150,150,Qt.KeepAspectRatio)
slot3.setPixmap(img_scaled3)
slot3.setScaledContents(True)
slot3.show()

main_window.setStyleSheet('font-size: 20px; background: BurlyWood')
#Чтобы показалось окно

main_window.show()
app.exec_()