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
    QVBoxLayout, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(832, 568)
        self.cam = QLabel(Form)
        self.cam.setObjectName(u"cam")
        self.cam.setGeometry(QRect(20, 30, 461, 431))
        self.cam.setStyleSheet(u"background-color: rgb(6, 255, 6);")
        self.widget = QWidget(Form)
        self.widget.setObjectName(u"widget")
        self.widget.setGeometry(QRect(510, 30, 151, 431))
        self.verticalLayout = QVBoxLayout(self.widget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.handButton = QPushButton(self.widget)
        self.handButton.setObjectName(u"handButton")

        self.verticalLayout.addWidget(self.handButton)

        self.faceButton = QPushButton(self.widget)
        self.faceButton.setObjectName(u"faceButton")

        self.verticalLayout.addWidget(self.faceButton)

        self.wangButton = QPushButton(self.widget)
        self.wangButton.setObjectName(u"wangButton")

        self.verticalLayout.addWidget(self.wangButton)

        self.goodsButton = QPushButton(self.widget)
        self.goodsButton.setObjectName(u"goodsButton")

        self.verticalLayout.addWidget(self.goodsButton)

        self.pipeButton = QPushButton(self.widget)
        self.pipeButton.setObjectName(u"pipeButton")

        self.verticalLayout.addWidget(self.pipeButton)

        self.entityButton = QPushButton(self.widget)
        self.entityButton.setObjectName(u"entityButton")

        self.verticalLayout.addWidget(self.entityButton)

        self.fengeButton = QPushButton(self.widget)
        self.fengeButton.setObjectName(u"fengeButton")

        self.verticalLayout.addWidget(self.fengeButton)

        self.openButton = QPushButton(self.widget)
        self.openButton.setObjectName(u"openButton")

        self.verticalLayout.addWidget(self.openButton)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.cam.setText(QCoreApplication.translate("Form", u"\u6444\u50cf\u5934", None))
        self.handButton.setText(QCoreApplication.translate("Form", u"\u624b\u52bf\u8bc6\u522b", None))
        self.faceButton.setText(QCoreApplication.translate("Form", u"\u4eba\u8138\u68c0\u6d4b", None))
        self.wangButton.setText(QCoreApplication.translate("Form", u"\u9762\u7f51", None))
        self.goodsButton.setText(QCoreApplication.translate("Form", u"\u7269\u4f53\u68c0\u6d4b", None))
        self.pipeButton.setText(QCoreApplication.translate("Form", u"\u7ba1\u9053\u59ff\u52bf", None))
        self.entityButton.setText(QCoreApplication.translate("Form", u"\u6574\u4f53", None))
        self.fengeButton.setText(QCoreApplication.translate("Form", u"\u81ea\u62cd\u5206\u5272", None))
        self.openButton.setText(QCoreApplication.translate("Form", u"\u6253\u5f00\u6444\u50cf\u5934", None))
    # retranslateUi

