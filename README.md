# oopprojlib

A small Python library checkout system demonstrating object-oriented programming. Members can check out available books and return only books borrowed in their name; the library prevents duplicate IDs and reports unknown records.

## Object model

- `Book` owns its catalog details and checkout state, and exposes availability without allowing callers to mutate the borrower directly.
- `Member` owns its identity and a read-only view of its borrowed book IDs.
- `Library` owns the catalog and member registry, coordinating checkout and return so both objects stay in sync.

## Run

Requires Python 3.10 or newer. From the repository root:

```bash
python -m unittest discover -s tests -v
python -m examples.checkout_demo
```

The demo checks out a book, prints its status, returns it, and prints the updated availability.
