"""Oleg Nagornyi HW #6.1"""

# імпорт класу UserDict для створення нової адресної книги.
from collections import UserDict

# клас Field для зберігання значень полів
class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self): # 
        return str(self.value)

# клас Name він пустий тому що не потрібно нічого перевіряти при створенні
class Name(Field):
	pass

# клас Phone наслідується від Field і перевіряє чи номер телефону складається з 10 цифр
class Phone(Field):
	def __init__(self, value):
		if value.isdigit() and len(value) == 10:
			super().__init__(value)
		else:
			raise ValueError("Номер телефону має містити 10 цифр")

# клас Record він буде зберігати записи
class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    # Метод для додавання номера телефону
    def add_phone(self, phone_number):
        phone = Phone(phone_number)
        self.phones.append(phone)

    # Метод для пошуку номера телефону
    def find_phone(self, phone_number):
        for phone in self.phones: # Цикл перебору номерів
            if phone.value == phone_number:
                return phone
        return None

    # Метод для видалення номера телефону
    def remove_phone(self, phone_number):
        phone = self.find_phone(phone_number)
        if phone: # Перевірка наявності номера
            self.phones.remove(phone)
            return phone
        return None

    # Метод для редагування номера телефону
    def edit_phone(self, old_phone, new_phone):
        phone = self.find_phone(old_phone)
        if phone: # Перевірка наявності номера
            index = self.phones.index(phone)
            self.phones[index] = Phone(new_phone) # Заміна старого номера на новий як об'єкт
        else:
            raise ValueError("Номер не знайдено")

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"

# клас AddressBook наслідується від UserDict і буде зберігати записи
class AddressBook(UserDict):
    def add_record(self, record):
        self.data[record.name.value] = record # Додавання запису як об'єкта

    # Метод для пошуку запису
    def find(self, name):
        return self.data.get(name)
    
    # Метод для видалення запису
    def delete(self, name):
        if name in self.data: # Перевірка наявності запису
            del self.data[name]


# Створення нової адресної книги
book = AddressBook()

    # Створення запису для John
john_record = Record("John")
john_record.add_phone("1234567890")
john_record.add_phone("5555555555")

    # Додавання запису John до адресної книги
book.add_record(john_record)

    # Створення та додавання нового запису для Jane
jane_record = Record("Jane")
jane_record.add_phone("9876543210")
book.add_record(jane_record)

    # Виведення всіх записів у книзі
for name, record in book.data.items():
    print(record)

    # Знаходження та редагування телефону для John
john = book.find("John")
john.edit_phone("1234567890", "1112223333")

print(john)  # Виведення: Contact name: John, phones: 1112223333; 5555555555

    # Пошук конкретного телефону в записі John
found_phone = john.find_phone("5555555555")
print(f"{john.name}: {found_phone}")  # Виведення: 5555555555

    # Видалення запису Jane
book.delete("Jane")