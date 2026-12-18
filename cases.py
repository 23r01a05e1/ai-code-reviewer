"""Buggy Python snippets. Each has asserts that the CORRECT code must pass."""

CASES = [
    {
        "name": "Off-by-one in range",
        "code": "def sum_to_n(n):\n    total = 0\n    for i in range(n):\n        total += i\n    return total\n",
        "checks": "assert sum_to_n(5) == 15\nassert sum_to_n(1) == 1",
    },
    {
        "name": "Wrong parity condition",
        "code": "def is_even(n):\n    return n % 2 == 1\n",
        "checks": "assert is_even(4) is True\nassert is_even(7) is False",
    },
    {
        "name": "Bad initial max (negatives)",
        "code": "def find_max(nums):\n    best = 0\n    for x in nums:\n        if x > best:\n            best = x\n    return best\n",
        "checks": "assert find_max([-3, -1, -7]) == -1\nassert find_max([2, 9, 4]) == 9",
    },
    {
        "name": "Division by zero on empty list",
        "code": "def average(nums):\n    return sum(nums) / len(nums)\n",
        "checks": "assert average([]) == 0\nassert average([2, 4]) == 3",
    },
    {
        "name": "Loop bound skips last char",
        "code": "def reverse_string(s):\n    out = ''\n    for i in range(len(s) - 1, 0, -1):\n        out += s[i]\n    return out\n",
        "checks": "assert reverse_string('abc') == 'cba'\nassert reverse_string('') == ''",
    },
    {
        "name": "Mutable default argument",
        "code": "def add_item(x, items=[]):\n    items.append(x)\n    return items\n",
        "checks": "assert add_item(1) == [1]\nassert add_item(2) == [2]",
    },
    {
        "name": "Binary search misses last element",
        "code": (
            "def binary_search(arr, target):\n"
            "    low, high = 0, len(arr) - 1\n"
            "    while low < high:\n"
            "        mid = (low + high) // 2\n"
            "        if arr[mid] == target:\n"
            "            return mid\n"
            "        elif arr[mid] < target:\n"
            "            low = mid + 1\n"
            "        else:\n"
            "            high = mid - 1\n"
            "    return -1\n"
        ),
        "checks": "assert binary_search([1, 3, 5, 7], 7) == 3\nassert binary_search([1, 3, 5, 7], 4) == -1",
    },
    {
        "name": "Factorial base case",
        "code": "def factorial(n):\n    if n == 1:\n        return 1\n    return n * factorial(n - 1)\n",
        "checks": "assert factorial(0) == 1\nassert factorial(5) == 120",
    },
    {
        "name": "Case-sensitive vowel count",
        "code": "def count_vowels(s):\n    return sum(1 for c in s if c in 'aeiou')\n",
        "checks": "assert count_vowels('AEIOU') == 5\nassert count_vowels('hello') == 2",
    },
    {
        "name": "Palindrome fails on odd length",
        "code": "def is_palindrome(s):\n    half = len(s) // 2\n    return s[:half] == s[half:][::-1]\n",
        "checks": "assert is_palindrome('racecar') is True\nassert is_palindrome('abba') is True\nassert is_palindrome('abc') is False",
    },
]
