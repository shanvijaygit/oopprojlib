from oopprojlib import Book, Library, Member


library = Library()
book = Book("B-101", "The Left Hand of Darkness", "Ursula K. Le Guin")
member = Member("M-7", "Alex")
library.add_book(book)
library.register_member(member)

library.checkout(book.book_id, member.member_id)
print(f"{book.title} checked out to {member.name}: {not book.is_available}")

library.return_book(book.book_id, member.member_id)
print(f"{book.title} available again: {book.is_available}")
