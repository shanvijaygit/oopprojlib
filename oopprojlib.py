"""A small object-oriented library lending system."""


class Book:
    """A catalog item that tracks whether it is currently borrowed."""

    def __init__(self, book_id: str, title: str, author: str) -> None:
        self._book_id = self._required_text(book_id, "book_id")
        self._title = self._required_text(title, "title")
        self._author = self._required_text(author, "author")
        self._borrower_id: str | None = None

    @staticmethod
    def _required_text(value: str, field: str) -> str:
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{field} must be a non-empty string")
        return value.strip()

    @property
    def book_id(self) -> str:
        return self._book_id

    @property
    def title(self) -> str:
        return self._title

    @property
    def author(self) -> str:
        return self._author

    @property
    def is_available(self) -> bool:
        return self._borrower_id is None

    @property
    def borrower_id(self) -> str | None:
        return self._borrower_id

    def _checkout(self, member_id: str) -> None:
        if not self.is_available:
            raise ValueError(f"'{self.title}' is already checked out")
        self._borrower_id = member_id

    def _checkin(self, member_id: str) -> None:
        if self._borrower_id != member_id:
            raise ValueError("This book is not checked out to that member")
        self._borrower_id = None


class Member:
    """A library member and the set of books they have borrowed."""

    def __init__(self, member_id: str, name: str) -> None:
        self._member_id = Book._required_text(member_id, "member_id")
        self._name = Book._required_text(name, "name")
        self._borrowed_book_ids: set[str] = set()

    @property
    def member_id(self) -> str:
        return self._member_id

    @property
    def name(self) -> str:
        return self._name

    @property
    def borrowed_book_ids(self) -> frozenset[str]:
        return frozenset(self._borrowed_book_ids)

    def _add_borrowed_book(self, book_id: str) -> None:
        self._borrowed_book_ids.add(book_id)

    def _remove_borrowed_book(self, book_id: str) -> None:
        self._borrowed_book_ids.remove(book_id)


class Library:
    """Coordinates the catalog, members, and checkout/return transactions."""

    def __init__(self) -> None:
        self._books: dict[str, Book] = {}
        self._members: dict[str, Member] = {}

    def add_book(self, book: Book) -> None:
        if book.book_id in self._books:
            raise ValueError(f"Book '{book.book_id}' is already in the catalog")
        self._books[book.book_id] = book

    def register_member(self, member: Member) -> None:
        if member.member_id in self._members:
            raise ValueError(f"Member '{member.member_id}' is already registered")
        self._members[member.member_id] = member

    def checkout(self, book_id: str, member_id: str) -> Book:
        book = self._get_book(book_id)
        member = self._get_member(member_id)
        book._checkout(member.member_id)
        member._add_borrowed_book(book.book_id)
        return book

    def return_book(self, book_id: str, member_id: str) -> Book:
        book = self._get_book(book_id)
        member = self._get_member(member_id)
        book._checkin(member.member_id)
        member._remove_borrowed_book(book.book_id)
        return book

    def _get_book(self, book_id: str) -> Book:
        try:
            return self._books[book_id]
        except KeyError:
            raise KeyError(f"Unknown book '{book_id}'") from None

    def _get_member(self, member_id: str) -> Member:
        try:
            return self._members[member_id]
        except KeyError:
            raise KeyError(f"Unknown member '{member_id}'") from None
