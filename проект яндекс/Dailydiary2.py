import sys
import io
import sqlite3
import random
import time
import datetime
import shutil
from pathlib import Path
from PyQt6 import uic
from PyQt6.QtWidgets import QApplication, QListWidget, QHeaderView, \
    QWidget, QLineEdit, QMainWindow, QListWidgetItem, QMessageBox, \
    QFileDialog, QInputDialog, QColorDialog, QTableWidgetItem, QAbstractItemView
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap, QColor, QBrush

template = """<?xml version="1.0" encoding="UTF-8"?>
<ui version="4.0">
 <class>MainWindow</class>
 <widget class="QMainWindow" name="MainWindow">
  <property name="geometry">
   <rect>
    <x>0</x>
    <y>0</y>
    <width>800</width>
    <height>660</height>
   </rect>
  </property>
  <property name="windowTitle">
   <string>MainWindow</string>
  </property>
  <widget class="QWidget" name="centralwidget">
   <widget class="QLineEdit" name="lineEdit">
    <property name="geometry">
     <rect>
      <x>30</x>
      <y>40</y>
      <width>540</width>
      <height>61</height>
     </rect>
    </property>
    <property name="font">
     <font>
      <pointsize>21</pointsize>
     </font>
    </property>
    <property name="text">
     <string/>
    </property>
   </widget>
   <widget class="QComboBox" name="comboBox">
    <property name="geometry">
     <rect>
      <x>575</x>
      <y>40</y>
      <width>115</width>
      <height>61</height>
     </rect>
    </property>
    <property name="font">
     <font>
      <pointsize>12</pointsize>
     </font>
    </property>
    <item>
     <property name="text">
      <string>Обычная</string>
     </property>
    </item>
    <item>
     <property name="text">
      <string>Важная</string>
     </property>
    </item>
    <item>
     <property name="text">
      <string>Срочная</string>
     </property>
    </item>
   </widget>
   <widget class="QPushButton" name="pushButton">
    <property name="geometry">
     <rect>
      <x>700</x>
      <y>40</y>
      <width>61</width>
      <height>31</height>
     </rect>
    </property>
    <property name="font">
     <font>
      <pointsize>28</pointsize>
     </font>
    </property>
    <property name="text">
     <string>+</string>
    </property>
   </widget>
   <widget class="QLabel" name="label">
    <property name="geometry">
     <rect>
      <x>30</x>
      <y>10</y>
      <width>161</width>
      <height>21</height>
     </rect>
    </property>
    <property name="text">
     <string/>
    </property>
   </widget>
   <widget class="QLabel" name="label_2">
    <property name="geometry">
     <rect>
      <x>30</x>
      <y>585</y>
      <width>500</width>
      <height>20</height>
     </rect>
    </property>
    <property name="text">
     <string/>
    </property>
   </widget>
   <widget class="QPushButton" name="pushButton_2">
    <property name="geometry">
     <rect>
      <x>700</x>
      <y>70</y>
      <width>61</width>
      <height>31</height>
     </rect>
    </property>
    <property name="font">
     <font>
      <pointsize>28</pointsize>
     </font>
    </property>
    <property name="text">
     <string>-</string>
    </property>
   </widget>
   <widget class="QPushButton" name="pushButton_3">
    <property name="geometry">
     <rect>
      <x>500</x>
      <y>8</y>
      <width>130</width>
      <height>26</height>
     </rect>
    </property>
    <property name="text">
     <string>Очистить день</string>
    </property>
   </widget>
   <widget class="QPushButton" name="pushButton_4">
    <property name="geometry">
     <rect>
      <x>635</x>
      <y>8</y>
      <width>126</width>
      <height>26</height>
     </rect>
    </property>
    <property name="text">
     <string>Сортировка</string>
    </property>
   </widget>
   <widget class="QTabWidget" name="tabWidget">
    <property name="geometry">
     <rect>
      <x>30</x>
      <y>110</y>
      <width>731</width>
      <height>461</height>
     </rect>
    </property>
    <property name="currentIndex">
     <number>0</number>
    </property>
    <widget class="QWidget" name="tab_3">
     <attribute name="title">
      <string>Понедельник</string>
     </attribute>
     <widget class="QListWidget" name="listWidget_2">
      <property name="geometry">
       <rect>
        <x>0</x>
        <y>0</y>
        <width>721</width>
        <height>431</height>
       </rect>
      </property>
      <property name="font">
       <font>
        <pointsize>21</pointsize>
       </font>
      </property>
     </widget>
    </widget>
    <widget class="QWidget" name="tab_4">
     <attribute name="title">
      <string>Вторник</string>
     </attribute>
     <widget class="QListWidget" name="listWidget_3">
      <property name="geometry">
       <rect>
        <x>0</x>
        <y>0</y>
        <width>721</width>
        <height>431</height>
       </rect>
      </property>
      <property name="font">
       <font>
        <pointsize>21</pointsize>
       </font>
      </property>
     </widget>
    </widget>
    <widget class="QWidget" name="tab_5">
     <attribute name="title">
      <string>Среда</string>
     </attribute>
     <widget class="QListWidget" name="listWidget_4">
      <property name="geometry">
       <rect>
        <x>0</x>
        <y>0</y>
        <width>721</width>
        <height>431</height>
       </rect>
      </property>
      <property name="font">
       <font>
        <pointsize>21</pointsize>
       </font>
      </property>
     </widget>
    </widget>
    <widget class="QWidget" name="tab_6">
     <attribute name="title">
      <string>Четверг</string>
     </attribute>
     <widget class="QListWidget" name="listWidget_5">
      <property name="geometry">
       <rect>
        <x>0</x>
        <y>0</y>
        <width>721</width>
        <height>431</height>
       </rect>
      </property>
      <property name="font">
       <font>
        <pointsize>21</pointsize>
       </font>
      </property>
     </widget>
    </widget>
    <widget class="QWidget" name="tab_7">
     <attribute name="title">
      <string>Пятница</string>
     </attribute>
     <widget class="QListWidget" name="listWidget_6">
      <property name="geometry">
       <rect>
        <x>0</x>
        <y>0</y>
        <width>721</width>
        <height>431</height>
       </rect>
      </property>
      <property name="font">
       <font>
        <pointsize>21</pointsize>
       </font>
      </property>
     </widget>
    </widget>
    <widget class="QWidget" name="tab_8">
     <attribute name="title">
      <string>Суббота</string>
     </attribute>
     <widget class="QListWidget" name="listWidget_7">
      <property name="geometry">
       <rect>
        <x>0</x>
        <y>0</y>
        <width>721</width>
        <height>431</height>
       </rect>
      </property>
      <property name="font">
       <font>
        <pointsize>21</pointsize>
       </font>
      </property>
     </widget>
    </widget>
    <widget class="QWidget" name="tab_9">
     <attribute name="title">
      <string>Воскресенье</string>
     </attribute>
     <widget class="QListWidget" name="listWidget_8">
      <property name="geometry">
       <rect>
        <x>0</x>
        <y>0</y>
        <width>721</width>
        <height>431</height>
       </rect>
      </property>
      <property name="font">
       <font>
        <pointsize>21</pointsize>
       </font>
      </property>
     </widget>
    </widget>
    <widget class="QWidget" name="tab_stat">
     <attribute name="title">
      <string>Статистика</string>
     </attribute>
     <widget class="QTextBrowser" name="textBrowser">
      <property name="geometry">
       <rect>
        <x>0</x>
        <y>0</y>
        <width>721</width>
        <height>431</height>
       </rect>
      </property>
     </widget>
    </widget>
    <widget class="QWidget" name="tab_bd">
     <attribute name="title">
      <string>База</string>
     </attribute>
     <widget class="QLineEdit" name="lineEdit_2">
      <property name="geometry">
       <rect>
        <x>0</x>
        <y>0</y>
        <width>721</width>
        <height>31</height>
       </rect>
      </property>
      <property name="placeholderText">
       <string>Поиск по задачам...</string>
      </property>
     </widget>
     <widget class="QTableWidget" name="tableWidget">
      <property name="geometry">
       <rect>
        <x>0</x>
        <y>36</y>
        <width>721</width>
        <height>395</height>
       </rect>
      </property>
     </widget>
    </widget>
    <widget class="QWidget" name="tab_foto">
     <attribute name="title">
      <string>Фото</string>
     </attribute>
     <widget class="QLabel" name="label_foto">
      <property name="geometry">
       <rect>
        <x>0</x>
        <y>0</y>
        <width>721</width>
        <height>380</height>
       </rect>
      </property>
      <property name="text">
       <string>Фото не выбрано</string>
      </property>
      <property name="alignment">
       <set>Qt::AlignCenter</set>
      </property>
     </widget>
     <widget class="QPushButton" name="pushButton_5">
      <property name="geometry">
       <rect>
        <x>0</x>
        <y>390</y>
        <width>200</width>
        <height>35</height>
       </rect>
      </property>
      <property name="text">
       <string>Выбрать фото</string>
      </property>
     </widget>
    </widget>
   </widget>
  </widget>
  <widget class="QMenuBar" name="menubar">
   <property name="geometry">
    <rect>
     <x>0</x>
     <y>0</y>
     <width>800</width>
     <height>22</height>
    </rect>
   </property>
   <widget class="QMenu" name="menu_file">
    <property name="title">
     <string>Файл</string>
    </property>
    <addaction name="action_save"/>
    <addaction name="action_load"/>
    <addaction name="separator"/>
    <addaction name="action_export"/>
    <addaction name="separator"/>
    <addaction name="action_exit"/>
   </widget>
   <widget class="QMenu" name="menu_tasks">
    <property name="title">
     <string>Задачи</string>
    </property>
    <addaction name="action_all_done"/>
    <addaction name="action_sort"/>
    <addaction name="action_undo"/>
    <addaction name="separator"/>
    <addaction name="action_clear_day"/>
    <addaction name="action_clear_all"/>
   </widget>
   <widget class="QMenu" name="menu_help">
    <property name="title">
     <string>Справка</string>
    </property>
    <addaction name="action_help"/>
    <addaction name="action_advice"/>
    <addaction name="action_log"/>
    <addaction name="action_about"/>
   </widget>
   <addaction name="menu_file"/>
   <addaction name="menu_tasks"/>
   <addaction name="menu_help"/>
  </widget>
  <widget class="QStatusBar" name="statusbar"/>
  <action name="action_save">
   <property name="text">
    <string>Сохранить в БД (Ctrl+S)</string>
   </property>
  </action>
  <action name="action_load">
   <property name="text">
    <string>Загрузить из БД</string>
   </property>
  </action>
  <action name="action_export">
   <property name="text">
    <string>Экспорт в txt</string>
   </property>
  </action>
  <action name="action_exit">
   <property name="text">
    <string>Выход</string>
   </property>
  </action>
  <action name="action_all_done">
   <property name="text">
    <string>Отметить все выполненными</string>
   </property>
  </action>
  <action name="action_sort">
   <property name="text">
    <string>Сортировать по важности</string>
   </property>
  </action>
  <action name="action_undo">
   <property name="text">
    <string>Вернуть удалённую (Ctrl+Z)</string>
   </property>
  </action>
  <action name="action_clear_day">
   <property name="text">
    <string>Очистить день</string>
   </property>
  </action>
  <action name="action_clear_all">
   <property name="text">
    <string>Очистить всю неделю</string>
   </property>
  </action>
  <action name="action_help">
   <property name="text">
    <string>Помощь (F1)</string>
   </property>
  </action>
  <action name="action_advice">
   <property name="text">
    <string>Совет дня</string>
   </property>
  </action>
  <action name="action_log">
   <property name="text">
    <string>Журнал действий</string>
   </property>
  </action>
  <action name="action_about">
   <property name="text">
    <string>О программе</string>
   </property>
  </action>
 </widget>
 <resources/>
 <connections/>
</ui>
"""

# глобальные переменные
DB_NAME = 'diary.db'
APP_DATA_DIR = Path.home() / '.daily_diary'
IMAGE_DIR = APP_DATA_DIR / 'images'
IMAGE_PATH_FILE = APP_DATA_DIR / 'image_path.txt'
DAYS = ['Понедельник', 'Вторник', 'Среда', 'Четверг', 'Пятница', 'Суббота', 'Воскресенье']
PRIORITY_NAMES = ['Обычная', 'Важная', 'Срочная']
day_lists = []
event_log = []
added_count = 0
deleted_count = 0
last_deleted_task = None
daily_tips = ['Начни с самого сложного дела', 'Не забудь попить воды', 'Сделай зарядку',
          'Лучше сделать сегодня чем завтра', 'Отдохни 10 минут после урока', 'Проверь домашку по информатике',
          'Ложись спать до 11 вечера', 'Выпиши все дела на бумажку и вычёркивай']


class DailyWork(QMainWindow):
    def __init__(self):
        super().__init__()
        design = io.StringIO(template)
        uic.loadUi(design, self)
        self.setWindowTitle('Daily diary')
        self.image_path = ''
        self.pushButton.clicked.connect(self.add_task)
        self.label.setStyleSheet("font-size: 20px; color: red;")
        self.pushButton_2.clicked.connect(self.delete_task)

        global day_lists
        day_lists = [self.listWidget_2, self.listWidget_3, self.listWidget_4, self.listWidget_5,
                  self.listWidget_6, self.listWidget_7, self.listWidget_8]
        print('programma zapustilas, spiskov:', len(day_lists))

        # сигналы
        self.lineEdit.returnPressed.connect(self.add_task)
        self.pushButton_3.clicked.connect(self.ochistit_den)
        self.pushButton_4.clicked.connect(self.sortirovka)
        self.pushButton_5.clicked.connect(self.vybrat_foto)
        self.tabWidget.currentChanged.connect(self.smena_vkladki)
        self.lineEdit_2.textChanged.connect(self.filtr_tablicy)
        self.tableWidget.cellDoubleClicked.connect(self.dvoynoy_klik)
        for sp in day_lists:
            sp.itemChanged.connect(self.obnovit_schetchik)

        # меню
        self.action_save.triggered.connect(self.sohranit_v_bd)
        self.action_load.triggered.connect(self.zagruzit_iz_bd)
        self.action_export.triggered.connect(self.eksport_txt)
        self.action_exit.triggered.connect(self.close)
        self.action_all_done.triggered.connect(self.otmetit_vse)
        self.action_sort.triggered.connect(self.sortirovka)
        self.action_undo.triggered.connect(self.otmena_udaleniya)
        self.action_clear_day.triggered.connect(self.ochistit_den)
        self.action_clear_all.triggered.connect(self.ochistit_vse)
        self.action_help.triggered.connect(self.pokazat_pomosh)
        self.action_advice.triggered.connect(self.sovet_dnya)
        self.action_log.triggered.connect(self.pokazat_log)
        self.action_about.triggered.connect(self.o_programme)

        # таблица
        self.tableWidget.setColumnCount(5)
        self.tableWidget.setHorizontalHeaderLabels(['№', 'День', 'Задача', 'Важность', 'Статус'])
        self.tableWidget.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.tableWidget.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        self.tableWidget.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)

        # мышка
        self.setMouseTracking(True)
        self.centralwidget.setMouseTracking(True)

        # всё остальное
        self.sozdat_bd()
        self.zagruzit_iz_bd()
        self.load_saved_image()
        today = datetime.date.today()
        day_index = today.weekday()
        self.tabWidget.setCurrentIndex(day_index)
        self.setWindowTitle('Daily diary - ' + str(today))
        self.obnovit_schetchik()
        self.zapis('программа запущена')

    # журнал
    def zapis(self, s):
        row = time.strftime('%H:%M:%S') + '  ' + s
        event_log.append(row)
        print(row)

    def pokazat_log(self):
        if len(event_log) == 0:
            QMessageBox.information(self, 'Журнал', 'Пока пусто')
            return
        text = ''
        start_index = len(event_log) - 15
        if start_index < 0:
            start_index = 0
        for i in range(start_index, len(event_log)):
            text = text + event_log[i] + '\n'
        text = text + '\nДобавлено: ' + str(added_count) + '\nУдалено: ' + str(deleted_count)
        QMessageBox.information(self, 'Журнал действий', text)

    # списки
    def sdelat_item(self, text, is_done, prior):
        item = QListWidgetItem(text)
        item.setFlags(item.flags() | Qt.ItemFlag.ItemIsUserCheckable)
        if is_done == 1:
            item.setCheckState(Qt.CheckState.Checked)
        else:
            item.setCheckState(Qt.CheckState.Unchecked)
        item.setData(Qt.ItemDataRole.UserRole, prior)
        item.setToolTip('Важность: ' + PRIORITY_NAMES[prior])
        if prior == 1:
            item.setForeground(QBrush(QColor('#d98200')))
        elif prior == 2:
            item.setForeground(QBrush(QColor('#d62828')))
        return item

    def add_task(self):
        global added_count
        text = self.lineEdit.text().strip()
        ind = self.tabWidget.currentIndex()
        if ind > 6:
            self.label.setText('!!Выбери день!!')
            return
        if text:
            prior = self.comboBox.currentIndex()
            item = self.sdelat_item(text, 0, prior)
            current_list = day_lists[ind]
            current_list.addItem(item)
            self.lineEdit.clear()
            self.label.setText('')
            added_count = added_count + 1
            self.zapis('добавлена задача "' + text + '" в ' + DAYS[ind])
        else:
            self.label.setText('!!Введите текст!!')

    def delete_task(self):
        global deleted_count, last_deleted_task
        ind = self.tabWidget.currentIndex()
        if ind > 6:
            self.label.setText('!!Выбери день!!')
            return
        current_list = day_lists[ind]
        selected = current_list.currentRow()
        if selected >= 0:
            it = current_list.item(selected)
            is_done = 0
            if it.checkState() == Qt.CheckState.Checked:
                is_done = 1
            prior = it.data(Qt.ItemDataRole.UserRole)
            if prior is None:
                prior = 0
            last_deleted_task = [ind, selected, it.text(), is_done, prior]
            current_list.takeItem(selected)
            deleted_count = deleted_count + 1
            self.label.setText('')
            self.zapis('удалена задача "' + last_deleted_task[2] + '"')
            self.obnovit_schetchik()
        else:
            self.label.setText('!!Выбери задачу!!')

    def otmena_udaleniya(self):
        global last_deleted_task
        if last_deleted_task is None:
            self.statusbar.showMessage('Нечего возвращать', 3000)
            return
        a = last_deleted_task[0]
        b = last_deleted_task[1]
        item = self.sdelat_item(last_deleted_task[2], last_deleted_task[3], last_deleted_task[4])
        if b > day_lists[a].count():
            b = day_lists[a].count()
        day_lists[a].insertItem(b, item)
        self.zapis('вернули задачу "' + last_deleted_task[2] + '"')
        last_deleted_task = None
        self.obnovit_schetchik()

    def otmetit_vse(self):
        ind = self.tabWidget.currentIndex()
        if ind > 6:
            return
        sp = day_lists[ind]
        sp.blockSignals(True)
        for i in range(sp.count()):
            sp.item(i).setCheckState(Qt.CheckState.Checked)
        sp.blockSignals(False)
        self.zapis('все задачи в ' + DAYS[ind] + ' отмечены')
        self.obnovit_schetchik()

    def ochistit_den(self):
        ind = self.tabWidget.currentIndex()
        if ind > 6:
            self.label.setText('!!Выбери день!!')
            return
        sp = day_lists[ind]
        if sp.count() == 0:
            self.label.setText('Список пуст')
            return
        answer = QMessageBox.question(self, 'Очистка', 'Точно очистить ' + DAYS[ind] + '?',
                                     QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if answer == QMessageBox.StandardButton.Yes:
            sp.clear()
            self.zapis('очищен день ' + DAYS[ind])
            self.obnovit_schetchik()

    def ochistit_vse(self):
        answer = QMessageBox.question(self, 'Очистка', 'Удалить ВСЕ задачи за неделю?',
                                     QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if answer == QMessageBox.StandardButton.Yes:
            for i in range(7):
                day_lists[i].clear()
            self.zapis('очищена вся неделя')
            self.obnovit_schetchik()

    def sortirovka(self):
        ind = self.tabWidget.currentIndex()
        if ind > 6:
            self.label.setText('!!Выбери день!!')
            return
        sp = day_lists[ind]
        task_items = []
        for i in range(sp.count()):
            it = sp.item(i)
            is_done = 0
            if it.checkState() == Qt.CheckState.Checked:
                is_done = 1
            prior = it.data(Qt.ItemDataRole.UserRole)
            if prior is None:
                prior = 0
            key = prior
            if is_done == 0:
                key = key + 10
            task_items.append([it.text(), is_done, prior, key])
        n = len(task_items)
        for i in range(n):
            for j in range(0, n - i - 1):
                if task_items[j][3] < task_items[j + 1][3]:
                    temp = task_items[j]
                    task_items[j] = task_items[j + 1]
                    task_items[j + 1] = temp
        sp.blockSignals(True)
        sp.clear()
        for a in task_items:
            sp.addItem(self.sdelat_item(a[0], a[1], a[2]))
        sp.blockSignals(False)
        self.zapis('отсортирован день ' + DAYS[ind])
        self.obnovit_schetchik()

    def obnovit_schetchik(self):
        vsego = 0
        gotovo = 0
        for i in range(7):
            sp = day_lists[i]
            for j in range(sp.count()):
                vsego = vsego + 1
                if sp.item(j).checkState() == Qt.CheckState.Checked:
                    gotovo = gotovo + 1
        ostalos = vsego - gotovo
        self.label_2.setText(
            'Всего: ' + str(vsego) + '  |  Выполнено: ' + str(gotovo) + '  |  Осталось: ' + str(ostalos))

    # база данных sqlite
    def sozdat_bd(self):
        try:
            con = sqlite3.connect(DB_NAME)
            cur = con.cursor()
            cur.execute("""CREATE TABLE IF NOT EXISTS tasks(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                den INTEGER,
                text TEXT,
                done INTEGER,
                prior INTEGER,
                pos INTEGER)""")
            con.commit()
            con.close()
            print('bd gotova')
        except:
            print('ne poluchilos sozdat bd')

    def sohranit_v_bd(self, tiho=False):
        try:
            con = sqlite3.connect(DB_NAME)
            cur = con.cursor()
            cur.execute('DELETE FROM tasks')
            kolvo = 0
            for i in range(7):
                sp = day_lists[i]
                for j in range(sp.count()):
                    it = sp.item(j)
                    is_done = 0
                    if it.checkState() == Qt.CheckState.Checked:
                        is_done = 1
                    prior = it.data(Qt.ItemDataRole.UserRole)
                    if prior is None:
                        prior = 0
                    cur.execute('INSERT INTO tasks(den, text, done, prior, pos) VALUES(?, ?, ?, ?, ?)',
                                (i, it.text(), is_done, prior, j))
                    kolvo = kolvo + 1
            con.commit()
            con.close()
            print('sohraneno zadach:', kolvo)
            if tiho == False:
                self.statusbar.showMessage('Сохранено задач: ' + str(kolvo), 4000)
                self.zapis('сохранено в БД: ' + str(kolvo))
        except:
            print('oshibka pri sohranenii')
            if tiho == False:
                self.statusbar.showMessage('Ошибка сохранения!', 4000)

    def zagruzit_iz_bd(self):
        try:
            con = sqlite3.connect(DB_NAME)
            cur = con.cursor()
            rezultat = cur.execute('SELECT den, text, done, prior FROM tasks ORDER BY den, pos').fetchall()
            con.close()
        except:
            print('ne smog zagruzit bd')
            return
        for i in range(7):
            day_lists[i].blockSignals(True)
            day_lists[i].clear()
        for row in rezultat:
            den = row[0]
            if den < 0 or den > 6:
                continue
            item = self.sdelat_item(row[1], row[2], row[3])
            day_lists[den].addItem(item)
        for i in range(7):
            day_lists[i].blockSignals(False)
        self.obnovit_schetchik()
        print('zagruzheno iz bd:', len(rezultat))
        self.zapis('загружено из БД: ' + str(len(rezultat)))

    def zapolnit_tablicu(self):
        self.tableWidget.setSortingEnabled(False)
        self.tableWidget.setRowCount(0)
        try:
            con = sqlite3.connect(DB_NAME)
            cur = con.cursor()
            rezultat = cur.execute('SELECT id, den, text, done, prior FROM tasks ORDER BY den, pos').fetchall()
            con.close()
        except:
            rezultat = []
            print('ne smog schitat bd dlya tablicy')
        self.tableWidget.setRowCount(len(rezultat))
        for i in range(len(rezultat)):
            row = rezultat[i]
            # номер
            a = QTableWidgetItem()
            a.setData(Qt.ItemDataRole.DisplayRole, row[0])
            self.tableWidget.setItem(i, 0, a)
            # день
            b = QTableWidgetItem(DAYS[row[1]])
            self.tableWidget.setItem(i, 1, b)
            # текст
            c = QTableWidgetItem(row[2])
            self.tableWidget.setItem(i, 2, c)
            # важность
            d = QTableWidgetItem(PRIORITY_NAMES[row[4]])
            if row[4] == 2:
                d.setBackground(QBrush(QColor(255, 160, 160)))
                d.setForeground(QBrush(QColor(0, 0, 0)))
            elif row[4] == 1:
                d.setBackground(QBrush(QColor(255, 220, 150)))
                d.setForeground(QBrush(QColor(0, 0, 0)))
            self.tableWidget.setItem(i, 3, d)
            if row[3] == 1:
                e = QTableWidgetItem('Выполнено')
                e.setBackground(QBrush(QColor(170, 230, 170)))
                e.setForeground(QBrush(QColor(0, 0, 0)))
            else:
                e = QTableWidgetItem('Не сделано')
            self.tableWidget.setItem(i, 4, e)
        self.tableWidget.setSortingEnabled(True)
        print('tablica zapolnena, strok:', len(rezultat))
        self.filtr_tablicy()

    def filtr_tablicy(self):
        slovo = self.lineEdit_2.text().lower()
        schet = 0
        for i in range(self.tableWidget.rowCount()):
            it = self.tableWidget.item(i, 2)
            if it is None:
                continue
            if slovo in it.text().lower():
                self.tableWidget.setRowHidden(i, False)
                schet = schet + 1
            else:
                self.tableWidget.setRowHidden(i, True)
        if slovo != '':
            self.statusbar.showMessage('Найдено: ' + str(schet), 3000)

    def dvoynoy_klik(self, row, col):
        den = self.tableWidget.item(row, 1).text()
        zadacha = self.tableWidget.item(row, 2).text()
        vazhnost = self.tableWidget.item(row, 3).text()
        status = self.tableWidget.item(row, 4).text()
        QMessageBox.information(self, 'Задача', 'День: ' + den + '\nЗадача: ' + zadacha +
                                '\nВажность: ' + vazhnost + '\nСтатус: ' + status)

    # вкладки и статистика
    def smena_vkladki(self, ind):
        self.label.setText('')
        if ind == 7:
            self.obnovit_statistiku()
        elif ind == 8:
            self.sohranit_v_bd(True)
            self.zapolnit_tablicu()

    def obnovit_statistiku(self):
        html = '<h2>Статистика недели</h2>'
        html = html + '<table border="1" cellpadding="6" cellspacing="0">'
        html = html + '<tr><th>День</th><th>Всего</th><th>Готово</th><th>Процент</th></tr>'
        vsego_vse = 0
        gotovo_vse = 0
        luchshiy = -1
        luchshiy_proc = -1
        hudshiy = -1
        hudshiy_proc = 101
        obychnyh = 0
        vazhnyh = 0
        srochnyh = 0
        nevypolnennye = []
        for i in range(7):
            sp = day_lists[i]
            vsego = sp.count()
            gotovo = 0
            for j in range(vsego):
                it = sp.item(j)
                prior = it.data(Qt.ItemDataRole.UserRole)
                if prior is None:
                    prior = 0
                if prior == 0:
                    obychnyh = obychnyh + 1
                elif prior == 1:
                    vazhnyh = vazhnyh + 1
                else:
                    srochnyh = srochnyh + 1
                if it.checkState() == Qt.CheckState.Checked:
                    gotovo = gotovo + 1
                else:
                    if prior == 2:
                        nevypolnennye.append(DAYS[i] + ': ' + it.text())
            if vsego > 0:
                proc = int(gotovo * 100 / vsego)
                if proc > luchshiy_proc:
                    luchshiy_proc = proc
                    luchshiy = i
                if proc < hudshiy_proc:
                    hudshiy_proc = proc
                    hudshiy = i
            else:
                proc = 0
            cvet = '#ffb3b3'
            if proc >= 70:
                cvet = '#b3ffb3'
            elif proc >= 30:
                cvet = '#fff3b3'
            html = html + '<tr><td>' + DAYS[i] + '</td><td>' + str(vsego) + '</td><td>' + str(gotovo) + \
                   '</td><td bgcolor="' + cvet + '"><font color="black">' + str(proc) + '%</font></td></tr>'
            vsego_vse = vsego_vse + vsego
            gotovo_vse = gotovo_vse + gotovo
        html = html + '</table>'

        if vsego_vse > 0:
            obshiy = int(gotovo_vse * 100 / vsego_vse)
        else:
            obshiy = 0
        html = html + '<p><b>Всего задач:</b> ' + str(vsego_vse) + '<br>'
        html = html + '<b>Выполнено:</b> ' + str(gotovo_vse) + ' (' + str(obshiy) + '%)</p>'
        if luchshiy != -1:
            html = html + '<p>Самый продуктивный день: <b>' + DAYS[luchshiy] + '</b> (' + str(luchshiy_proc) + '%)<br>'
            html = html + 'Самый ленивый день: <b>' + DAYS[hudshiy] + '</b> (' + str(hudshiy_proc) + '%)</p>'
        else:
            html = html + '<p>Задач пока нет, добавь что-нибудь :)</p>'
        html = html + '<h3>По важности</h3><ul>'
        html = html + '<li>Обычных: ' + str(obychnyh) + '</li>'
        html = html + '<li>Важных: ' + str(vazhnyh) + '</li>'
        html = html + '<li>Срочных: ' + str(srochnyh) + '</li></ul>'
        if len(nevypolnennye) > 0:
            html = html + '<h3>Срочные и не сделанные!</h3><ul>'
            for s in nevypolnennye:
                html = html + '<li><font color="red">' + s + '</font></li>'
            html = html + '</ul>'
        self.textBrowser.setHtml(html)
        print('statistika obnovlena')

    # файлы
    def eksport_txt(self):
        file_path = QFileDialog.getSaveFileName(self, 'Сохранить в файл', 'diary.txt', 'Текстовые файлы (*.txt)')[0]
        if file_path == '':
            return
        try:
            f = open(file_path, 'w', encoding='utf-8')
            kolvo = 0
            for i in range(7):
                sp = day_lists[i]
                for j in range(sp.count()):
                    it = sp.item(j)
                    is_done = 0
                    if it.checkState() == Qt.CheckState.Checked:
                        is_done = 1
                    prior = it.data(Qt.ItemDataRole.UserRole)
                    if prior is None:
                        prior = 0
                    f.write(DAYS[i] + ';' + str(is_done) + ';' + str(prior) + ';' + it.text() + '\n')
                    kolvo = kolvo + 1
            f.close()
            self.zapis('экспорт в ' + file_path + ', задач: ' + str(kolvo))
            self.statusbar.showMessage('Экспортировано: ' + str(kolvo), 4000)
        except:
            QMessageBox.warning(self, 'Ошибка', 'Не получилось записать файл')

    # Работа с изображениями
    def show_image(self, pixmap):
        """Показывает изображение с сохранением пропорций."""
        scaled_pixmap = pixmap.scaled(
            self.label_foto.size(),
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation
        )
        self.label_foto.setPixmap(scaled_pixmap)

    def load_saved_image(self):
        """Загружает ранее выбранное изображение при запуске программы."""
        saved_image_path = None

        try:
            if IMAGE_PATH_FILE.exists():
                saved_image_path = Path(IMAGE_PATH_FILE.read_text(encoding='utf-8').strip())
            else:
                # Поддержка старого файла foto.txt из предыдущей версии программы.
                legacy_path_file = Path('foto.txt')
                if legacy_path_file.exists():
                    old_image_path = Path(legacy_path_file.read_text(encoding='utf-8').strip())
                    if old_image_path.is_file():
                        IMAGE_DIR.mkdir(parents=True, exist_ok=True)
                        saved_image_path = IMAGE_DIR / ('diary_photo' + old_image_path.suffix.lower())
                        if old_image_path.resolve() != saved_image_path.resolve():
                            shutil.copy2(old_image_path, saved_image_path)
                        APP_DATA_DIR.mkdir(parents=True, exist_ok=True)
                        IMAGE_PATH_FILE.write_text(str(saved_image_path), encoding='utf-8')

            if saved_image_path is None or not saved_image_path.is_file():
                return

            pixmap = QPixmap(str(saved_image_path))
            if pixmap.isNull():
                self.label_foto.setText('Не удалось загрузить фото')
                return

            self.image_path = str(saved_image_path)
            self.show_image(pixmap)
        except (OSError, ValueError) as error:
            print('Не удалось загрузить сохранённое фото:', error)

    def vybrat_foto(self):
        source_path = QFileDialog.getOpenFileName(
            self, 'Выбрать картинку', '', 'Картинки (*.png *.jpg *.jpeg *.bmp)'
        )[0]
        if not source_path:
            return

        source_image = Path(source_path)
        pixmap = QPixmap(str(source_image))
        if pixmap.isNull():
            QMessageBox.warning(self, 'Ошибка', 'Это не картинка')
            return

        try:
            APP_DATA_DIR.mkdir(parents=True, exist_ok=True)
            IMAGE_DIR.mkdir(parents=True, exist_ok=True)

            saved_image_path = IMAGE_DIR / ('diary_photo' + source_image.suffix.lower())
            if source_image.resolve() != saved_image_path.resolve():
                shutil.copy2(source_image, saved_image_path)

            IMAGE_PATH_FILE.write_text(str(saved_image_path), encoding='utf-8')
            self.image_path = str(saved_image_path)
            self.show_image(pixmap)
            self.zapis('выбрано и сохранено фото ' + str(saved_image_path))
            self.statusbar.showMessage('Фото сохранено', 3000)
        except (OSError, shutil.Error) as error:
            QMessageBox.warning(self, 'Ошибка', 'Не получилось сохранить фото: ' + str(error))

    # ---------- справка ----------
    def pokazat_pomosh(self):
        text = 'Как пользоваться:\n\n'
        text = text + '1. Напиши задачу и нажми + или Enter\n'
        text = text + '2. Выбери важность в списке справа от строки\n'
        text = text + '3. Чтобы удалить, выбери задачу и нажми - или Delete\n'
        text = text + '4. Ставь галочки у выполненных дел\n\n'
        text = text + 'Горячие клавиши:\n'
        text = text + 'Ctrl+S - сохранить в базу\n'
        text = text + 'Ctrl+Z - вернуть удалённую\n'
        text = text + 'Ctrl+вправо / влево - сменить вкладку\n'
        text = text + 'Alt+1...7 - перейти на день недели\n'
        text = text + 'Esc - очистить строку ввода'
        QMessageBox.information(self, 'Помощь', text)

    def sovet_dnya(self):
        tip_index = random.randint(0, len(daily_tips) - 1)
        QMessageBox.information(self, 'Совет дня', daily_tips[tip_index])

    def o_programme(self):
        QMessageBox.about(self, 'О программе', 'Daily diary\nЕжедневник на PyQt6\nПроект для Яндекса, 2 курс')

    # ---------- клавиатура ----------
    def keyPressEvent(self, event):
        key = event.key()
        modifiers = event.modifiers()
        print('nazhata key:', key)
        number_keys = [Qt.Key.Key_1, Qt.Key.Key_2, Qt.Key.Key_3, Qt.Key.Key_4, Qt.Key.Key_5, Qt.Key.Key_6, Qt.Key.Key_7]
        if key == Qt.Key.Key_Escape:
            self.lineEdit.clear()
            self.label.setText('')
        elif key == Qt.Key.Key_Delete:
            self.delete_task()
        elif key == Qt.Key.Key_F1:
            self.pokazat_pomosh()
        elif key == Qt.Key.Key_S and modifiers == Qt.KeyboardModifier.ControlModifier:
            self.sohranit_v_bd()
        elif key == Qt.Key.Key_Z and modifiers == Qt.KeyboardModifier.ControlModifier:
            self.otmena_udaleniya()
        elif key == Qt.Key.Key_Right and modifiers == Qt.KeyboardModifier.ControlModifier:
            current_tab = self.tabWidget.currentIndex()
            if current_tab < self.tabWidget.count() - 1:
                self.tabWidget.setCurrentIndex(current_tab + 1)
        elif key == Qt.Key.Key_Left and modifiers == Qt.KeyboardModifier.ControlModifier:
            current_tab = self.tabWidget.currentIndex()
            if current_tab > 0:
                self.tabWidget.setCurrentIndex(current_tab - 1)
        elif key in number_keys and modifiers == Qt.KeyboardModifier.AltModifier:
            day_index = number_keys.index(key)
            self.tabWidget.setCurrentIndex(day_index)
        else:
            super().keyPressEvent(event)

    # ---------- мышка ----------
    def mouseMoveEvent(self, event):
        x = int(event.position().x())
        y = int(event.position().y())
        self.statusbar.showMessage('Курсор: x=' + str(x) + ' y=' + str(y))

    # ---------- закрытие ----------
    def closeEvent(self, event):
        answer = QMessageBox.question(self, 'Выход', 'Сохранить задачи перед выходом?',
                                     QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No |
                                     QMessageBox.StandardButton.Cancel)
        if answer == QMessageBox.StandardButton.Cancel:
            event.ignore()
        elif answer == QMessageBox.StandardButton.Yes:
            self.sohranit_v_bd(True)
            print('vyhod s sohraneniem')
            event.accept()
        else:
            print('vyhod bez sohraneniya')
            event.accept()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = DailyWork()
    ex.show()
    sys.exit(app.exec())

# сборка в exe (урок 8):
# pip install pyinstaller
# pyinstaller --onefile --noconsole Dailydiary.py
