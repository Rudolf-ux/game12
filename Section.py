class Section:

    def __init__(self, name, max_person):
        self.name = name
        self.max_person = max_person

    @property
    def name(self):
        return self.name


    def __str__(self):
        return (f" name : {self.name} | max_peson: {self.max_person}")


if __name__ == '__main__':
    sect1 = Section ("Pedro", 14)
    sect2 = Section ("Nikon", 12)
