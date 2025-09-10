from abc import ABC, abstractmethod


class AbstractProduct(ABC):
    @abstractmethod
    def get_description(self):
        """Возвращает строку с описанием товара"""
        pass


class Product(AbstractProduct):
    def __init__(self, name: str, quantity: int, price: float):
        self.name = name
        self.quantity = quantity
        self.__price = 0.0  # Приватное свойство
        self.set_price(price)  # Используем сеттер для установки цены с проверкой

    def get_price(self):
        """Геттер: возвращает текущую цену"""
        return self.__price

    def set_price(self, new_price: float):
        """Сеттер: устанавливает новую цену с проверкой"""
        if new_price < 0:
            raise ValueError("Цена не может быть меньше нуля!")
        self.__price = new_price

    def get_description(self):
        return f"Товар: {self.name}"

    def __add__(self, other):
        if isinstance(other, Product):
            total_quantity = self.quantity + other.quantity
            total_value = (self.get_price() * self.quantity) + (other.get_price() * other.quantity)
            average_price = total_value / total_quantity if total_quantity > 0 else 0
            new_product = Product(f"{self.name} + {other.name}", total_quantity, average_price)
            return new_product
        else:
            raise TypeError("Можно складывать только объекты Product")

    def __lt__(self, other):
        if isinstance(other, Product):
            return self.get_price() < other.get_price()
        else:
            raise TypeError("Можно сравнивать только объекты Product")

    def __gt__(self, other):
        if isinstance(other, Product):
            return self.get_price() > other.get_price()
        else:
            raise TypeError("Можно сравнивать только объекты Product")

    def __str__(self):
        return f"{self.name} (Количество: {self.quantity}, Цена: {self.get_price()})"


class Book(Product):
    def __init__(self, name: str, quantity: int, price: float, author: str):
        super().__init__(name, quantity, price)
        self.author = author

    def get_description(self):
        return f"Книга: {self.name}, Автор: {self.author}"

    def __str__(self):
        return f"Книга: {self.name}, Автор: {self.author} (Количество: {self.quantity}, Цена: {self.get_price()})"


class Laptop(Product):
    def __init__(self, name: str, quantity: int, price: float, brand: str):
        super().__init__(name, quantity, price)
        self.brand = brand

    def get_description(self):
        return f"Ноутбук: {self.name}, Бренд: {self.brand}"

    def __str__(self):
        return f"Ноутбук: {self.name}, Бренд: {self.brand} (Количество: {self.quantity}, Цена: {self.get_price()})"
