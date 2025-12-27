from collections import UserDict

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

class Name(Field):
    pass

class Phone(Field):
    def __init__(self, value):
        # Валідація: номер має складатися рівно з 10 цифр
        if not (len(value) == 10 and value.isdigit()):
            raise ValueError("Номер телефону має містити 10 цифр.")
        super().__init__(value)

class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone_number):
        self.phones.append(Phone(phone_number))

    def remove_phone(self, phone_number):
        phone_to_remove = self.find_phone(phone_number)
        if phone_to_remove:
            self.phones.remove(phone_to_remove)

    def edit_phone(self, old_number, new_number):
        phone_to_edit = self.find_phone(old_number)
        if not phone_to_edit:
            raise ValueError(f"Номер {old_number} не знайдено.")
        
        # Створення нового об'єкта Phone автоматично запустить валідацію
        new_phone = Phone(new_number)
        
        idx = self.phones.index(phone_to_edit)
        self.phones[idx] = new_phone

    def find_phone(self, phone_number):
        for p in self.phones:
            if p.value == phone_number:
                return p
        return None

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"

class AddressBook(UserDict):
    def add_record(self, record):
        # Ключ — ім'я контакту, значення — об'єкт Record
        self.data[record.name.value] = record

    def find(self, name):
        return self.data.get(name)

    def delete(self, name):
        if name in self.data:
            del self.data[name]

    def __str__(self):
        if not self.data:
            return "AddressBook is empty."
        return "\n".join(str(record) for record in self.data.values())
    
# Приклад використання:
if __name__ == "__main__":
    book = AddressBook()

    # Створення запису
    john = Record("John")
    john.add_phone("1234567890")
    john.add_phone("0987654321")
    book.add_record(john)

    # Пошук та редагування
    found_john = book.find("John")
    if found_john:
        found_john.edit_phone("1234567890", "1112223334")

    print(book)