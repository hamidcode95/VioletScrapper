from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtCore import QCoreApplication


class Ui_Dialog(object):
    def setupUi(self, Dialog):
        Dialog.setObjectName("Dialog")
        Dialog.resize(351, 152)
        self.DoneLable = QtWidgets.QLabel(Dialog)
        self.DoneLable.setGeometry(QtCore.QRect(30, 30, 311, 51))
        font = QtGui.QFont()
        font.setFamily("NPIPaveh")
        font.setPointSize(18)
        self.DoneLable.setFont(font)
        self.DoneLable.setObjectName("DoneLable")
        self.okButton = QtWidgets.QPushButton(Dialog)
        self.okButton.setGeometry(QtCore.QRect(130, 100, 101, 41))
        self.okButton.clicked.connect(self.closeApp)
        font = QtGui.QFont()
        font.setFamily("NPIPaveh")
        font.setPointSize(12)
        self.okButton.setFont(font)
        self.okButton.setObjectName("okButton")

        self.retranslateUi(Dialog)
        QtCore.QMetaObject.connectSlotsByName(Dialog)

    def closeApp(self):
        QCoreApplication.instance().quit()

    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Dialog", "Done"))
        self.DoneLable.setText(_translate("Dialog", "Scrapping Done Succesfully !"))
        self.okButton.setText(_translate("Dialog", "OK"))


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Dialog = QtWidgets.QDialog()
    ui = Ui_Dialog()
    ui.setupUi(Dialog)
    Dialog.show()
    sys.exit(app.exec_())
