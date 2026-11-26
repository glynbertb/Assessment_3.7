def extract_unique_letters(full_name: str) -> list[str]:
    """Extract lowercase alphabetic characters without duplicates or symbols/spaces."""
    seen = set()
    unique_letters = []

    for char in full_name.lower():
        if char.isalpha() and char not in seen:
            seen.add(char)
            unique_letters.append(char)

    return unique_letters


def bubble_sort_letters(letters: list[str]) -> list[str]:
    """Sort a list of single-character strings in ascending order using Bubble Sort."""
    arr = letters.copy()
    n = len(arr)

    for i in range(n - 1):
        swapped = False
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break

    return arr


def main() -> None:
    full_name = "glynbert baquiran"
    unsorted_array = extract_unique_letters(full_name)
    sorted_array = bubble_sort_letters(unsorted_array)

    print("\n--BUBBLE SORTING PROCESS--")
    print("\nFull Name:", full_name)
    print("Unsorted Array:", unsorted_array)
    print("Sorted Array:  ", sorted_array)


if __name__ == "__main__":
    main()