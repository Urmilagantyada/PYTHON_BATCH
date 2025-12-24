class Book:
    total_books=0
    def __init__(self,title,author):
        self.title=title
        self.author=author
        Book.total_books+=1
    @classmethod
    def from_string(cls,book_str):
        title,author=book_str.split("-")
        if cls.is_valid_title(title):
            return cls(title,author)
    @staticmethod
    def is_valid_title(title):
        return  len(title)>=3
obj=Book("python","urmila")
obj2=Book.from_string("aassdfr-urmila")
obj3=Book.from_string("ab-ravi")
print(Book.total_books)



