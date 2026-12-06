import unittest

from oopprojlib import Book, Library, Member


class LibraryCheckoutTests(unittest.TestCase):
    def setUp(self) -> None:
        self.library = Library()
        self.book = Book("B-101", "The Left Hand of Darkness", "Ursula K. Le Guin")
        self.member = Member("M-7", "Alex")
        self.library.add_book(self.book)
        self.library.register_member(self.member)

    def test_checkout_and_return_update_both_objects(self) -> None:
        checked_out = self.library.checkout("B-101", "M-7")

        self.assertIs(checked_out, self.book)
        self.assertFalse(self.book.is_available)
        self.assertEqual(self.book.borrower_id, "M-7")
        self.assertEqual(self.member.borrowed_book_ids, frozenset({"B-101"}))

        self.library.return_book("B-101", "M-7")
        self.assertTrue(self.book.is_available)
        self.assertIsNone(self.book.borrower_id)
        self.assertEqual(self.member.borrowed_book_ids, frozenset())

    def test_cannot_checkout_a_book_twice(self) -> None:
        self.library.checkout("B-101", "M-7")
        self.library.register_member(Member("M-8", "Sam"))

        with self.assertRaisesRegex(ValueError, "already checked out"):
            self.library.checkout("B-101", "M-8")

    def test_only_borrowing_member_can_return_book(self) -> None:
        self.library.checkout("B-101", "M-7")
        other_member = Member("M-8", "Sam")
        self.library.register_member(other_member)

        with self.assertRaisesRegex(ValueError, "not checked out to that member"):
            self.library.return_book("B-101", "M-8")

        self.assertEqual(self.member.borrowed_book_ids, frozenset({"B-101"}))
        self.assertEqual(other_member.borrowed_book_ids, frozenset())
        self.assertFalse(self.book.is_available)

    def test_rejects_duplicate_catalog_and_member_ids(self) -> None:
        with self.assertRaisesRegex(ValueError, "already in the catalog"):
            self.library.add_book(Book("B-101", "Different title", "Another author"))
        with self.assertRaisesRegex(ValueError, "already registered"):
            self.library.register_member(Member("M-7", "Another name"))

    def test_unknown_ids_are_reported(self) -> None:
        with self.assertRaisesRegex(KeyError, "Unknown book"):
            self.library.checkout("missing", "M-7")
        with self.assertRaisesRegex(KeyError, "Unknown member"):
            self.library.checkout("B-101", "missing")

    def test_book_fields_must_not_be_blank(self) -> None:
        with self.assertRaisesRegex(ValueError, "title must be a non-empty string"):
            Book("B-102", "  ", "Author")


if __name__ == "__main__":
    unittest.main()
