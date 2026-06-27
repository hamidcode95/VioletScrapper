from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_MinimumPrices(object):
    def setupUi(self, MinimumPrices):
        MinimumPrices.setObjectName("MinimumPrices")
        MinimumPrices.resize(401, 680)
        self.priceTextBrowser = QtWidgets.QTextBrowser(MinimumPrices)
        self.priceTextBrowser.setGeometry(QtCore.QRect(0, 0, 401, 680))
        self.priceTextBrowser.setObjectName("priceTextBrowser")
        self.priceTextBrowser.setOpenExternalLinks(True)
        minPrices = self.append_text()
        print(minPrices)
        final_minPrices = '\n'.join(minPrices)
        self.priceTextBrowser.setText(final_minPrices)

        self.retranslateUi(MinimumPrices)
        QtCore.QMetaObject.connectSlotsByName(MinimumPrices)

    def append_text(self):
        with open('prices.txt', 'r') as pr:
            prices = pr.readlines()
        return prices

    def retranslateUi(self, MinimumPrices):
        _translate = QtCore.QCoreApplication.translate
        MinimumPrices.setWindowTitle(_translate("MinimumPrices", "Minimum Prices"))


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MinimumPrices = QtWidgets.QFrame()
    ui = Ui_MinimumPrices()
    ui.setupUi(MinimumPrices)
    MinimumPrices.show()
    sys.exit(app.exec_())
