from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_ProductsUrlList(object):
    def setupUi(self, ProductsUrlList):
        ProductsUrlList.setObjectName("ProductsUrlList")
        ProductsUrlList.resize(401, 680)
        self.textBrowser = QtWidgets.QTextBrowser(ProductsUrlList)
        self.textBrowser.setGeometry(QtCore.QRect(0, 0, 401, 681))
        self.textBrowser.setObjectName("textBrowser")
        self.textBrowser.setOpenExternalLinks(True)
        links = self.append_text()
        print(links)
        final_links = '\n'.join(links)
        self.textBrowser.setText(final_links)

        self.retranslateUi(ProductsUrlList)
        QtCore.QMetaObject.connectSlotsByName(ProductsUrlList)

    def append_text(self):
        with open('links.txt', 'r') as lin:
            lins = lin.readlines()
        return lins

    def retranslateUi(self, ProductsUrlList):
        _translate = QtCore.QCoreApplication.translate
        ProductsUrlList.setWindowTitle(_translate("ProductsUrlList", "Product List"))


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    ProductsUrlList = QtWidgets.QFrame()
    ui = Ui_ProductsUrlList()
    ui.setupUi(ProductsUrlList)
    ProductsUrlList.show()
    sys.exit(app.exec_())
