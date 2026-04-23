class Publication:
    def __init__(self,title,author,year):
        self.title=title
        self.athor=author
        self.year=year

    def _str(self):
        return f'{self.title} by {self.athor} on {self.year}'

class Book(Publication):
    def __init__(self,title,author,year,pages):
       super().__init__(title,author,year)
       self.pages=pages
    def __str__(self):
        base = super().__str__()
        return "f{base} by {author} on {year}"
    def get_book_info(self):
        return str(self)
    def __lt__(self, other):
        return self.pages<other.pages

book1 =("Алеша","Роман Самойлов",1977,3500)
book2 =("Преступление и Преступление","Алексей Половников",1250,3000)
publication1= Publication ("Наука и Алеша","Венгалби",2024)
print(book1)
print(publication1)
print(book2)
print(publication1)
print(book1 < book2)
print(book2 < book1)
print(book1.get_book_info())