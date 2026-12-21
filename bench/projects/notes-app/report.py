"""The office's report: the notes as CSV rows."""


def rows(notes):
    yield ["title", "done"]
    for note in notes:
        yield [note["title"], "yes" if note["done"] else "no"]
