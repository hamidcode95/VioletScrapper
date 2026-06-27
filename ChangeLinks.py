from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_ChangLinks(object):
    def setupUi(self, ChangLinks):
        ChangLinks.setObjectName("ChangLinks")
        ChangLinks.resize(401, 680)
        self.changeTextBrowser = QtWidgets.QTextBrowser(ChangLinks)
        self.changeTextBrowser.setGeometry(QtCore.QRect(0, 0, 401, 680))
        self.changeTextBrowser.setObjectName("changeTextBrowser")
        self.changeTextBrowser.setOpenExternalLinks(True)
        changeLinks = self.append_text()
        print(changeLinks)
        final_changeLinks = '\n'.join(changeLinks)
        self.changeTextBrowser.setText(final_changeLinks)

        self.retranslateUi(ChangLinks)
        QtCore.QMetaObject.connectSlotsByName(ChangLinks)

    def append_text(self):
        with open('change.txt', 'r', encoding='utf-8') as ch:
            changes = ch.readlines()
        return changes

    def retranslateUi(self, ChangLinks):
        _translate = QtCore.QCoreApplication.translate
        ChangLinks.setWindowTitle(_translate("ChangLinks", "Links to Change"))


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    ChangLinks = QtWidgets.QFrame()
    ui = Ui_ChangLinks()
    ui.setupUi(ChangLinks)
    ChangLinks.show()
    sys.exit(app.exec_())
