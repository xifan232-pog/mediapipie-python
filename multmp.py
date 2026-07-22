# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'multmp.ui'
##
## Created by: Qt User Interface Compiler version 6.11.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QLabel, QPushButton, QSizePolicy,
    QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(832, 568)
        self.cam = QLabel(Form)
        self.cam.setObjectName(u"cam")
        self.cam.setGeometry(QRect(20, 30, 461, 431))
        self.cam.setStyleSheet(u"background-color: rgb(6, 255, 6);")
        self.handButton = QPushButton(Form)
        self.handButton.setObjectName(u"handButton")
        self.handButton.setGeometry(QRect(510, 30, 121, 41))
        self.faceButton = QPushButton(Form)
        self.faceButton.setObjectName(u"faceButton")
        self.faceButton.setGeometry(QRect(670, 30, 121, 41))
        self.wangButton = QPushButton(Form)
        self.wangButton.setObjectName(u"wangButton")
        self.wangButton.setGeometry(QRect(510, 100, 121, 41))
        self.goodsButton = QPushButton(Form)
        self.goodsButton.setObjectName(u"goodsButton")
        self.goodsButton.setGeometry(QRect(670, 100, 121, 41))
        self.pipeButton = QPushButton(Form)
        self.pipeButton.setObjectName(u"pipeButton")
        self.pipeButton.setGeometry(QRect(510, 180, 121, 41))
        self.entityButton = QPushButton(Form)
        self.entityButton.setObjectName(u"entityButton")
        self.entityButton.setGeometry(QRect(670, 180, 121, 41))
        self.fengeButton = QPushButton(Form)
        self.fengeButton.setObjectName(u"fengeButton")
        self.fengeButton.setGeometry(QRect(510, 270, 121, 41))
        self.openButton = QPushButton(Form)
        self.openButton.setObjectName(u"openButton")
        self.openButton.setGeometry(QRect(670, 270, 121, 41))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.cam.setText(QCoreApplication.translate("Form", u"\u6444\u50cf\u5934", None))
        self.handButton.setText(QCoreApplication.translate("Form", u"\u624b\u52bf\u8bc6\u522b", None))
        self.faceButton.setText(QCoreApplication.translate("Form", u"\u4eba\u8138\u8bc6\u522b", None))
        self.wangButton.setText(QCoreApplication.translate("Form", u"\u9762\u7f51", None))
        self.goodsButton.setText(QCoreApplication.translate("Form", u"\u7269\u4f53\u68c0\u6d4b", None))
        self.pipeButton.setText(QCoreApplication.translate("Form", u"\u7ba1\u9053\u59ff\u52bf", None))
        self.entityButton.setText(QCoreApplication.translate("Form", u"\u6574\u4f53", None))
        self.fengeButton.setText(QCoreApplication.translate("Form", u"\u81ea\u62cd\u5206\u5272", None))
        self.openButton.setText(QCoreApplication.translate("Form", u"\u6253\u5f00\u6444\u50cf\u5934", None))
    # retranslateUi

