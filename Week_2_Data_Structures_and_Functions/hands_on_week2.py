"""
Week 2 Hands-On: Data Structures and Functions
----------------------------------------------
1. Working with Lists, Tuples, Dictionaries, and Sets
2. Data Transformations: Sum of Squares, Filtering (lambda & comprehension), Recursion
"""


def sum_of_squares(numbers: list[int]) -> int:
    """Return the sum of squares using list comprehension."""
    return sum(x ** 2 for x in numbers)


def filter_above_threshold(numbers: list[int], threshold: int) -> list[int]:
    """Filter numbers strictly greater than threshold using lambda + filter."""
    return list(filter(lambda x: x > threshold, numbers))


def recursive_sum(numbers: list[int]) -> int:
    """Recursively compute the sum of a list of integers."""
    if not numbers:
        return 0
    return numbers[0] + recursive_sum(numbers[1:])


def main() -> None:
    sample = [2, 5, 8, 11, 14, 17]
    print("=== 1. Data Transformations ===")
    print("Input list         :", sample)
    print("Sum of squares     :", sum_of_squares(sample))
    print("Filtered (> 8)     :", filter_above_threshold(sample, 8))
    print("Recursive sum      :", recursive_sum(sample))

    print("\n=== 2. Data Structures (Dict & Set) ===")
    tags_a = {"python", "data", "sql", "python"}
    tags_b = {"sql", "pandas", "numpy"}
    student_scores = {"Alice": 91, "Bob": 84, "Charlie": 95}
    print("Unique tags_a      :", tags_a)
    print("Common tags        :", tags_a & tags_b)
    print("Top student        :", max(student_scores.items(), key=lambda kv: kv[1]))


if __name__ == "__main__":
    main()

