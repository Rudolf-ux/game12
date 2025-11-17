from Section import Section



class Person:


    __section = set()

    def __init__(self, fio, phone):
        self.__fio = fio
        self.__phone = phone

    @property
    def fio(self):
        return self.__fio

    @fio.setter
    def fio(self, value):
        self.__fio = value

    @property
    def phone(self):
        return self.__phone

    @phone.setter
    def phone(self, value):
        self.phone = value

    def add_section(self, value):
        if isinstance(value, Section):
            self.__section.add(value)

    def del_section(self, section_name):
        for i in self.__section:
            if i.__name = section_name:
                self.__sections.discard(i)



    def __str__(self):
        return (f"fio: {self.__fio} | phone: {self.__phone} | {self.__section}")


if __name__ == '__main__':
    person = Person("fio", "123")
    print(person)
    # person.add_section("бокс")
    # person.add_section("аэробика")
    # print(person)
