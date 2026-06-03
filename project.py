from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import *
from PyQt5.QtWidgets import QWidget
import json

def load_from_json():
    try:
        with open("sales.json","r") as file:
            return json.load(file)
    except (json.JSONDecodeError,FileNotFoundError):
        return []

def save_to_json(products):
    with open("sales.json","w") as f:
        json.dump(products,f,indent=4)

class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Inventory system")
        self.setMinimumSize(420,300)
        self.setStyleSheet("font-size: 20px;")
        grid = QGridLayout()
        self.mahsulotlar_button = QPushButton("Products")
        self.statistics_button = QPushButton("Statistics")
        grid.addWidget(self.mahsulotlar_button,0,0,1,3)
        grid.addWidget(self.statistics_button,1,0,1,3)
        self.text_edit = QTextEdit()
        grid.addWidget(self.text_edit,2,0,1,3)
        self.mahsulotlar_button.clicked.connect(self.products)
        self.statistics_button.clicked.connect(self.statistics)
        self.setLayout(grid)
    def products(self):
        with open("sales.json","r") as file:
            data = json.load(file)
            self.text_edit.clear()
            self.text_edit.setText("INVENTORY PRODUCTS\n")
            for product in data["products"]:
                if product["name"].strip().lower() == "".strip().lower():
                    self.text_edit.setText("This product is currently unavailable!")
                else:
                    self.text_edit.append(f"{product['name']} -> {product['total']}")
    def statistics(self):
        with open("sales.json","r") as f:
            data = json.load(f)
            full_sold = 0
            max_sold = 0
            self.text_edit.clear()
            self.text_edit.setText("Statistics\n")
            max_product = ""
            count = 0
            for sale in data["sales"]:
                full_sold+=sale["qty"]
                if sale["qty"] > max_sold:
                    max_sold = sale["qty"]
                    max_product = sale["product"]
                    count = len(data["sales"])
            self.text_edit.append(f"Full Products: {full_sold}\nMost_sold: {max_product}\nProduct's quantity in the system: {count}")
            


app = QApplication([])
window = Window()
window.show()
app.exec()