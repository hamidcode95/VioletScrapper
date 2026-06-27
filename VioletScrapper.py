from PyQt5 import QtCore, QtGui, QtWidgets
from selenium import webdriver
from selenium.webdriver.common.by import By
import time


class Ui_WizardPage(object):
    def setupUi(self, WizardPage):
        WizardPage.setObjectName("WizardPage")
        WizardPage.setEnabled(True)
        WizardPage.resize(702, 429)
        palette = QtGui.QPalette()
        WizardPage.setPalette(palette)
        WizardPage.setMouseTracking(False)
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap("viollet-beauty-logo.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        WizardPage.setWindowIcon(icon)
        WizardPage.setAutoFillBackground(True)
        WizardPage.setStyleSheet("")
        WizardPage.setSubTitle("")
        self.URLinput = QtWidgets.QLineEdit(WizardPage)
        self.URLinput.setGeometry(QtCore.QRect(170, 150, 471, 31))
        self.URLinput.setAutoFillBackground(False)
        self.URLinput.setObjectName("URLinput")
        self.addUrl = QtWidgets.QPushButton(WizardPage)
        self.addUrl.setGeometry(QtCore.QRect(550, 230, 93, 41))
        font = QtGui.QFont()
        font.setFamily("Rockwell Extra Bold")
        font.setBold(True)
        font.setWeight(75)
        self.addUrl.setFont(font)
        self.addUrl.setObjectName("addUrl")
        self.ProductLabel = QtWidgets.QLabel(WizardPage)
        self.addUrl.clicked.connect(self.addUrlClicked)
        self.ProductLabel.setGeometry(QtCore.QRect(60, 150, 101, 31))
        font = QtGui.QFont()
        font.setFamily("NPIPaveh")
        font.setPointSize(12)
        self.ProductLabel.setFont(font)
        self.ProductLabel.setObjectName("ProductLabel")
        self.linksList = QtWidgets.QPushButton(WizardPage)
        self.linksList.setGeometry(QtCore.QRect(80, 370, 131, 51))
        font = QtGui.QFont()
        font.setFamily("Rockwell Extra Bold")
        font.setBold(True)
        font.setWeight(75)
        self.linksList.setFont(font)
        self.linksList.setObjectName("linksList")
        self.linksTochange = QtWidgets.QPushButton(WizardPage)
        self.linksList.clicked.connect(self.linksListClicked)
        self.linksTochange.setGeometry(QtCore.QRect(540, 370, 131, 51))
        font = QtGui.QFont()
        font.setFamily("Rockwell Extra Bold")
        font.setPointSize(7)
        font.setBold(True)
        font.setWeight(75)
        self.linksTochange.setFont(font)
        self.linksTochange.setObjectName("linksTochange")
        self.linksTochange.clicked.connect(self.linksTochangeClicked)
        self.VioletLogo = QtWidgets.QLabel(WizardPage)
        self.VioletLogo.setGeometry(QtCore.QRect(130, 10, 131, 121))
        self.VioletLogo.setAutoFillBackground(False)
        self.VioletLogo.setStyleSheet("")
        self.VioletLogo.setText("")
        self.VioletLogo.setTextFormat(QtCore.Qt.AutoText)
        self.VioletLogo.setPixmap(QtGui.QPixmap("viollet-beauty-logo.png"))
        self.VioletLogo.setScaledContents(True)
        self.VioletLogo.setObjectName("VioletLogo")
        self.SnappShopLogo = QtWidgets.QLabel(WizardPage)
        self.SnappShopLogo.setGeometry(QtCore.QRect(490, 10, 141, 121))
        self.SnappShopLogo.setText("")
        self.SnappShopLogo.setPixmap(QtGui.QPixmap("new Shop.png"))
        self.SnappShopLogo.setScaledContents(True)
        self.SnappShopLogo.setObjectName("SnappShopLogo")
        self.HamidCodeLogo = QtWidgets.QLabel(WizardPage)
        self.HamidCodeLogo.setGeometry(QtCore.QRect(280, -10, 191, 151))
        self.HamidCodeLogo.setText("")
        self.HamidCodeLogo.setPixmap(QtGui.QPixmap("HamidCodeLogo.png"))
        self.HamidCodeLogo.setScaledContents(True)
        self.HamidCodeLogo.setObjectName("HamidCodeLogo")
        self.startScrap = QtWidgets.QPushButton(WizardPage)
        self.startScrap.setGeometry(QtCore.QRect(310, 270, 121, 81))
        font = QtGui.QFont()
        font.setFamily("Rockwell Extra Bold")
        font.setPointSize(10)
        font.setBold(True)
        font.setWeight(75)
        self.startScrap.setFont(font)
        self.startScrap.setObjectName("startScrap")
        self.priceInput = QtWidgets.QLineEdit(WizardPage)
        self.startScrap.clicked.connect(self.startScrappingClicked)
        self.priceInput.setGeometry(QtCore.QRect(170, 230, 113, 31))
        self.priceInput.setObjectName("priceInput")
        self.PriceLabel = QtWidgets.QLabel(WizardPage)
        self.PriceLabel.setGeometry(QtCore.QRect(60, 230, 101, 31))
        font = QtGui.QFont()
        font.setFamily("NPIPaveh")
        font.setPointSize(10)
        font.setBold(False)
        font.setWeight(50)
        self.PriceLabel.setFont(font)
        self.PriceLabel.setObjectName("PriceLabel")
        self.consoleInput = QtWidgets.QLineEdit(WizardPage)
        self.consoleInput.setGeometry(QtCore.QRect(170, 190, 471, 31))
        self.consoleInput.setAutoFillBackground(False)
        self.consoleInput.setObjectName("consoleInput")
        self.ConsoleLabel = QtWidgets.QLabel(WizardPage)
        self.ConsoleLabel.setGeometry(QtCore.QRect(60, 190, 101, 31))
        font = QtGui.QFont()
        font.setFamily("NPIPaveh")
        font.setPointSize(12)
        self.ConsoleLabel.setFont(font)
        self.ConsoleLabel.setObjectName("ConsoleLabel")
        self.linksTochange_2 = QtWidgets.QPushButton(WizardPage)
        self.linksTochange_2.setGeometry(QtCore.QRect(310, 370, 121, 51))
        font = QtGui.QFont()
        font.setFamily("Rockwell Extra Bold")
        font.setPointSize(7)
        font.setBold(True)
        font.setWeight(75)
        self.linksTochange_2.setFont(font)
        self.linksTochange_2.setObjectName("linksTochange_2")
        self.linksTochange_2.clicked.connect(self.linksTochange_2Clicked)
        self.retranslateUi(WizardPage)
        self.addUrl.clicked.connect(self.URLinput.clear)  # type: ignore
        self.addUrl.clicked.connect(self.priceInput.clear)  # type: ignore
        self.addUrl.clicked.connect(self.consoleInput.clear)  # type: ignore
        QtCore.QMetaObject.connectSlotsByName(WizardPage)

    def addUrlClicked(self):
        filenames = ['links.txt', 'prices.txt', 'ConsoleLink.txt']
        for file in filenames:
            with open(file, 'a') as lpc:
                if file == 'links.txt':
                    lpc.write(self.URLinput.text())
                    lpc.write('\n')
                elif file == 'prices.txt':
                    lpc.write(self.priceInput.text())
                    lpc.write('\n')
                elif file == 'ConsoleLink.txt':
                    lpc.write(self.consoleInput.text())
                    lpc.write('\n')

    def startScrappingClicked(self):
        with open('prices.txt', 'r') as pr:
            prices = pr.readlines()
        with open('ConsoleLink.txt', 'r') as c:
            console_links = c.readlines()
        driver = webdriver.Edge()
        with open('links.txt', 'r') as f:
            with open('change.txt', 'w', encoding='utf-8') as r:
                i = 0
                while True:
                    #print(prices)
                    #print(console_links)
                    price_to_compare = prices[i]
                    link_to_change = console_links[i]
                    print(price_to_compare)
                    print(link_to_change)
                    url = f.readline()
                    if url != '':
                        driver.get(url)
                    time.sleep(3)
                    seller = ''
                    title = ''
                    price = ''
                    try:
                        seller = driver.find_element(By.XPATH,
                                                     '//*[@id="main"]/div/div/div[2]/div/div/div/div[2]/div[1]/div/div/div/a/span')
                        print(seller.text)
                        title = driver.find_element(By.XPATH,
                                                    '//*[@id="main"]/div/div/div[1]/div/div[2]/div[2]/div[1]/div[1]/div/h1')
                        print(title.text)
                        try:
                            price = driver.find_element(By.XPATH,
                                                        '//*[@id="main"]/div/div/div[1]/div/div[2]/div[2]/div[2]/div/div[1]/div/div/div[1]/div[2]/p/span')
                        except:
                            price = driver.find_element(By.XPATH,
                                                        '//*[@id="main"]/div/div/div[1]/div/div[2]/div[2]/div[2]/div/div[1]/div/div/div[1]/div/p/span')

                        pp = price.text.split(',')
                        final_price = ''.join(pp)
                        print(final_price)

                        name = title.text

                        if seller.text == 'ویولت':
                            print('OK')
                            i += 1
                        elif int(final_price) > int(price_to_compare):
                            print('You Should Change The Price!')
                            r.write(name)
                            r.write('\n')
                            r.write(link_to_change)
                            r.write('\n')
                            i += 1
                        else:
                            i += 1
                            print('Bith Im Here at the Last ELSE')
                            continue
                    except:
                        title = driver.find_element(By.XPATH,
                                                    '//*[@id="main"]/div/div/div[1]/div/div[2]/div[2]/div[1]/div[1]/div/h1')
                        print(title.text)
                        name = title.text
                        print('This Product is not Reachable!')
                        r.write(name)
                        r.write('\n')
                        r.write('ناموجود')
                        r.write('\n')
                        r.write(link_to_change)
                        r.write('\n')
                        i += 1

        driver.close()
        with open('Done.py') as don:
            exec(don.read())

    def linksListClicked(self):
        with open('ProductsList.py') as prod:
            exec(prod.read())

    def linksTochangeClicked(self):
        with open('ChangeLinks.py') as chn:
            exec(chn.read())

    def linksTochange_2Clicked(self):
        with open('minPrice.py') as mip:
            exec(mip.read())

    def retranslateUi(self, WizardPage):
        _translate = QtCore.QCoreApplication.translate
        WizardPage.setWindowTitle(_translate("WizardPage", "WizardPage"))
        self.addUrl.setWhatsThis(_translate("WizardPage", "Add URL to List"))
        self.addUrl.setText(_translate("WizardPage", "Add URL"))
        self.ProductLabel.setText(_translate("WizardPage", "Product URL :"))
        self.linksList.setText(_translate("WizardPage", "Products List"))
        self.linksTochange.setText(_translate("WizardPage", "Links To Change"))
        self.startScrap.setText(_translate("WizardPage", "Start \n"
                                                         "Scarpping"))
        self.PriceLabel.setText(_translate("WizardPage", "Minimum Price :"))
        self.ConsoleLabel.setText(_translate("WizardPage", "Console URL :"))
        self.linksTochange_2.setText(_translate("WizardPage", "Min. Prices"))


if __name__ == "__main__":
    import sys

    app = QtWidgets.QApplication(sys.argv)
    WizardPage = QtWidgets.QWizardPage()
    ui = Ui_WizardPage()
    ui.setupUi(WizardPage)
    WizardPage.show()
    sys.exit(app.exec_())
