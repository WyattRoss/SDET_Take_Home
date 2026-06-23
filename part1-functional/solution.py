"""
List Deduplication

This can be done in one line of python, list(dict.fromkeys(lst)) would work, but I don't think it's very readable.
Instead I'll write a loop and use a set. This means my solution only works for lists with hashable contents.
"""

def remove_duplicates(items: list) -> list:
    seen = set()
    result = []
    for element in items:
        if element not in seen:
            seen.add(element)
            result.append(element)
    return result

class TestDeduplication:
    def test_numbers(self):
        data = [1, 2, 3, 2, 4, 1, 5]
        result = remove_duplicates(data)

        assert data == [1, 2, 3, 2, 4, 1, 5] # no side effects
        assert result == [1, 2, 3, 4, 5] # desired result

    def test_singular(self):
        data = [1, 1, 1]
        result = remove_duplicates(data)

        assert data == [1, 1, 1] # no side effects
        assert result == [1] # desired result

    def test_empty(self):
        data = []
        result = remove_duplicates(data)

        assert data == [] # no side effects
        assert result == [] # desired result
