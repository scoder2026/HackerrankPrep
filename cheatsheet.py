# =============================================================
# PYTHON HACKERRANK CHEAT SHEET
# =============================================================


# -------------------------------------------------------------
# VARIABLES & DATA TYPES
# -------------------------------------------------------------
name = "Stacey"       # str  — text, always in quotes
age = 42              # int  — whole number
score = 9.5           # float — decimal
is_ready = True       # bool — True or False

print(type(age))      # <class 'int'>


# -------------------------------------------------------------
# IF / ELIF / ELSE
# -------------------------------------------------------------
score = 75

if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
else:
    print("F")

# Python checks top to bottom and stops at the first match.
# Colon : is required. Indent (4 spaces) is required.


# -------------------------------------------------------------
# FOR LOOPS
# -------------------------------------------------------------
for i in range(5):        # 0, 1, 2, 3, 4  (starts at 0)
    print(i)

for i in range(1, 6):     # 1, 2, 3, 4, 5  (up to but NOT including 6)
    print(i)

fruits = ["apple", "banana", "cherry"]
for fruit in fruits:      # loop over a list
    print(fruit)


# -------------------------------------------------------------
# FUNCTIONS
# -------------------------------------------------------------
def greet(name):
    print("Hello, " + name)

greet("Stacey")           # Hello, Stacey

def add(a, b):
    return a + b          # return gives a value back

result = add(3, 5)
print(result)             # 8

# print = just displays. return = gives value back to use elsewhere.


# -------------------------------------------------------------
# LISTS
# -------------------------------------------------------------
numbers = [3, 7, 1, 9, 4]

print(numbers[0])         # 3  — first item (index starts at 0)
print(numbers[-1])        # 4  — last item

numbers.append(10)        # add to end
numbers.remove(1)         # remove a value

print(len(numbers))       # number of items
print(sum(numbers))       # add them all up
print(min(numbers))       # smallest
print(max(numbers))       # largest

# Slicing
s = "hello world"
print(s[0:5])             # hello
print(s[6:])              # world


# -------------------------------------------------------------
# DICTIONARIES
# -------------------------------------------------------------
person = {
    "name": "Stacey",
    "age": 42
}

print(person["name"])     # Stacey
person["city"] = "Denver" # add new key
person["age"] = 43        # update existing key

if "name" in person:      # check if key exists
    print("found it")

for key, value in person.items():   # loop over all pairs
    print(key, ":", value)

# Counting pattern — used constantly on HackerRank
letters = ["a", "b", "a", "c", "a", "b"]
counts = {}
for letter in letters:
    counts[letter] = counts.get(letter, 0) + 1
print(counts)             # {'a': 3, 'b': 2, 'c': 1}

# counts.get(key, 0) = get current value, or 0 if not there yet


# -------------------------------------------------------------
# STRINGS
# -------------------------------------------------------------
s = "hello world"

print(len(s))             # 11
print(s.upper())          # HELLO WORLD
print(s.lower())          # hello world
print(s[0])               # h
print(s[-1])              # d

words = s.split()         # ['hello', 'world']
print("ell" in s)         # True
print(s.startswith("he")) # True
print(s.endswith("lo"))   # False


# CASE & FORMATTING
s = "hello world"
s.capitalize()            # "Hello world"  — first letter only
s.title()                 # "Hello World"  — first letter of each word
s.strip()                 # removes whitespace from both ends
s.lstrip()                # removes whitespace from left only
s.rstrip()                # removes whitespace from right only


# SEARCHING
s.find("world")           # 6   — index of first match, -1 if not found
s.index("world")          # 6   — same but raises error if not found
s.count("l")              # 3   — how many times substring appears


# REPLACING & JOINING
s.replace("world", "there")    # "hello there"
s.split(" ")                   # ["hello", "world"]
" ".join(["hello", "world"])   # "hello world"  — opposite of split

# str() — convert int to string so it can be joined
"Level " + str(5)              # "Level 5"


# CHECKING CONTENT TYPE
"abc".isalpha()           # True  — only letters
"123".isdigit()           # True  — only digits
"abc123".isalnum()        # True  — letters and/or digits, no spaces/symbols
"   ".isspace()           # True  — only whitespace
"hello".islower()         # True
"HELLO".isupper()         # True


# SLICING
s = "hello"
s[1:4]                    # "ell"   — from index 1 up to (not including) 4
s[::2]                    # "hlo"   — every other character
s[::-1]                   # "olleh" — reverses the string


# IMPORTANT: strings are immutable — methods return a NEW string, never modify original
s = "hello"
s.upper()                 # returns "HELLO" but s is still "hello"
s = s.upper()             # reassign to keep the result


# list() ON A STRING — splits into individual characters
s = "stacey"
list(s)                   # ['s','t','a','c','e','y']  — spaces included too
chars = list(s)
chars[0] = "S"            # can't do this directly on a string (immutable)
result = "".join(chars)   # "Stacey"  — join stitches list back into string


# -------------------------------------------------------------
# TUPLES
# -------------------------------------------------------------
# A tuple is like a list but immutable — can't be changed after creation.
t = ("a", "x")
t[0]                      # "a"
t[1]                      # "x"

# zip() produces tuples automatically
list(zip("abc", "xyz"))   # [('a','x'), ('b','y'), ('c','z')]

# zip() pairs up characters by position, stops at the shorter string
list(zip("ab", "wxyz"))   # [('a','w'), ('b','x')]  — 'y' and 'z' dropped

# Single-item tuple needs a trailing comma
t = (42,)                 # tuple
t = (42)                  # NOT a tuple — just the number 42


# -------------------------------------------------------------
# WHILE TRUE + BREAK PATTERN
# -------------------------------------------------------------
# Use when the exit condition depends on something calculated inside the loop.

# Example: count overlapping substring occurrences
def count_substring(string, sub_string):
    count = 0
    start = 0
    while True:
        position = string.find(sub_string, start)
        if position == -1:     # not found — exit the loop
            break
        count += 1
        start = position + 1   # move by 1 (not len) to catch overlaps
    return count

# string.find(sub, start) — searches from start position, returns -1 if not found
# moving start by 1 (not len) is what catches overlapping matches


# -------------------------------------------------------------
# PATTERN: SLIDING WINDOW — check every chunk of fixed size
# -------------------------------------------------------------
# string[i : i+n]  grabs n characters starting at index i
# Loop i across the string to check every possible chunk

string = "ABCDCDC"
sub = "CDC"

for i in range(len(string)):
    if string[i:i+len(sub)] == sub:   # grab chunk same size as sub, compare
        print(i)                       # 2, 4

# number of chars grabbed = stop - start = (i + len(sub)) - i = len(sub)
# always the same width — just slides one step right each iteration


# -------------------------------------------------------------
# RETURN LEN — PARTIAL MARKS STRATEGY
# -------------------------------------------------------------
# return len(array) counts all items and returns the total.
# It earns partial marks when the answer IS the full count.
# It fails when filtering is required (e.g., count only positives).

def count_positive(numbers):
    # return len(numbers)                         # wrong — counts everything
    return len([n for n in numbers if n > 0])   # correct — filters first


# -------------------------------------------------------------
# BRUTE FORCE — GET PARTIAL MARKS FIRST
# -------------------------------------------------------------
# Brute force = solve the obvious way without worrying about speed.
# Always passes small test cases → earns partial marks.
# Strategy: get brute force working, submit, then optimize.

# Example: find two numbers that add up to target (brute force O(n²))
def find_pair(array, target):
    for i in range(len(array)):
        for j in range(i + 1, len(array)):
            if array[i] + array[j] == target:
                return True
    return False


# -------------------------------------------------------------
# TYPE HINTS — READING FUNCTION SIGNATURES
# -------------------------------------------------------------
# Type hints label what goes in and what comes out. Python doesn't enforce them.

def check_spam(message: str, spam_words: list[str]) -> str:
    pass
# message: str         → input must be a string
# spam_words: list[str]→ input must be a list of strings
# -> str               → this function will return a string


# -------------------------------------------------------------
# COMPARISON OPERATORS
# -------------------------------------------------------------
5 != 3      # True  — not equal to
5 == 5      # True  — equal to
5 > 3       # True  — greater than
5 < 3       # False — less than
5 >= 5      # True  — greater than or equal to
5 <= 4      # False — less than or equal to


# -------------------------------------------------------------
# STRINGS — SINGLE vs DOUBLE QUOTES
# -------------------------------------------------------------
"spam"          # valid
'spam'          # also valid — identical result

"it's a trap"   # use double quotes when string contains apostrophe
'say "hello"'   # use single quotes when string contains double quotes


# -------------------------------------------------------------
# ODD / EVEN CHECK
# -------------------------------------------------------------
# % 2 is the ONLY modulo you need for odd/even. Never use % 0 — crashes.

n = 7
if n % 2 == 0:
    print("even")
else:
    print("odd")

# 4 % 2 == 0  → even
# 7 % 2 == 1  → odd


# -------------------------------------------------------------
# RANGE CHECK — IS NUMBER BETWEEN TWO VALUES?
# -------------------------------------------------------------
n = 5

if 1 <= n <= 10:    # inclusive (includes 1 and 10)
    print("in range")

if 1 < n < 10:      # exclusive (excludes 1 and 10)
    print("in range")

# also valid, just more verbose:
if n >= 1 and n <= 10:
    print("in range")


# -------------------------------------------------------------
# DIVISION OPERATORS
# -------------------------------------------------------------
7 / 2     # = 3.5   — true division, always returns a float
7 // 2    # = 3     — floor division, drops remainder, returns int
7 % 2     # = 1     — modulo, returns the remainder only

# Analogy: dividing 7 cookies among 2 people
#   /  → 3.5 cookies each (exact)
#   // → 3 cookies each (whole only)
#   %  → 1 cookie left over

10 / 3    # = 3.3333...
10 // 3   # = 3
10 % 3    # = 1

# When to use:
#   /   exact value needed (averages, prices)
#   //  whole number only (splitting into groups, indexes)
#   %   check divisibility, odd/even, remainder logic
#   NEVER use % 0 — always crashes


# -------------------------------------------------------------
# IF / RETURN SYNTAX
# -------------------------------------------------------------
# Colon : is required after every condition.
# return line must be indented (4 spaces).
# return exits the function immediately — nothing after it runs.

# if condition:
#     return value

# if condition:
#     return value
# else:
#     return other_value

# if condition:
#     return value
# elif other_condition:
#     return other_value
# else:
#     return fallback

# Real examples:
# if x > 10:
#     return True

# if not s:           # guard clause — handle empty input before anything else
#     return s        # empty string "" is falsy in Python, so "not s" = "if empty"


# -------------------------------------------------------------
# PATTERN: STRING COMPRESSION (run-length encoding)
# -------------------------------------------------------------
# Count consecutive repeated characters and compress them.
# "aabcccdddd" → "a2bc3d4"
# "abc"        → "abc"  (no shorter, return original)

def compress_string(s):
    if not s:                           # guard clause — return empty string safely
        return s

    compressed = ""
    count = 1

    for i in range(1, len(s)):
        if s[i] == s[i - 1]:           # same as previous — keep counting
            count += 1
        else:
            compressed += s[i - 1]     # write the letter
            if count > 1:
                compressed += str(count)  # only add number if more than 1
            count = 1                   # reset for next letter

    # write the last group — loop ends before it's written
    compressed += s[-1]
    if count > 1:
        compressed += str(count)

    if len(compressed) < len(s):       # only return compressed if shorter
        return compressed
    return s

print(compress_string("aabcccdddd"))   # a2bc3d4
print(compress_string("abc"))          # abc
print(compress_string("aaaa"))         # a4

# Key concepts used:
#   s[i - 1]     — previous character (why loop starts at 1, not 0)
#   str(count)   — convert number to string so it can join the text
#   s[-1]        — last character in the string
#   if not s     — guard clause catches empty string before crash


# -------------------------------------------------------------
# PATTERN: ARRAY MANIPULATION
# -------------------------------------------------------------
def sum_evens(numbers):
    total = 0
    for num in numbers:
        if num % 2 == 0:    # % gives remainder — 0 means even
            total = total + num
    return total

print(sum_evens([1, 2, 3, 4, 5, 6]))   # 12


# -------------------------------------------------------------
# PATTERN: HASHMAP — FIND FIRST DUPLICATE
# -------------------------------------------------------------
def first_duplicate(numbers):
    seen = {}
    for num in numbers:
        if num in seen:
            return num        # seen before = duplicate
        seen[num] = True      # mark as visited
    return -1

print(first_duplicate([2, 3, 5, 3, 7, 2]))   # 3


# -------------------------------------------------------------
# PATTERN: HASHMAP — FIND MOST FREQUENT
# -------------------------------------------------------------
def most_frequent(items):
    counts = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1

    best = None
    best_count = 0
    for item, count in counts.items():
        if count > best_count:
            best = item
            best_count = count
    return best

print(most_frequent(["a", "b", "a", "c", "a", "b"]))   # a


# -------------------------------------------------------------
# SORTING
# -------------------------------------------------------------

# Built-in sort — use this almost always
numbers = [3, 7, 1, 9, 4]
numbers.sort()                # modifies the list in place
print(numbers)                # [1, 3, 4, 7, 9]

numbers.sort(reverse=True)    # descending
print(numbers)                # [9, 7, 4, 3, 1]

# sorted() — returns a NEW list, original unchanged
original = [3, 7, 1, 9, 4]
new_list = sorted(original)
print(original)               # [3, 7, 1, 9, 4]  — unchanged
print(new_list)               # [1, 3, 4, 7, 9]

# Sort strings alphabetically
words = ["banana", "apple", "cherry"]
words.sort()
print(words)                  # ['apple', 'banana', 'cherry']


# CUSTOM SORT — sort by a specific property using key=
# key= tells Python: "use this value to decide the order"

# Sort by string length
words = ["banana", "fig", "apple", "kiwi"]
words.sort(key=len)
print(words)                  # ['fig', 'kiwi', 'apple', 'banana']

# Sort a list of tuples by the second value
pairs = [("alice", 3), ("bob", 1), ("carol", 2)]
pairs.sort(key=lambda x: x[1])
print(pairs)                  # [('bob', 1), ('carol', 2), ('alice', 3)]

# lambda x: x[1] means "for each item x, sort by x[1]"
# Think of lambda as a tiny one-line function with no name

# Sort list of dicts by a field
people = [{"name": "Alice", "age": 30}, {"name": "Bob", "age": 25}]
people.sort(key=lambda p: p["age"])
print(people)                 # Bob first (age 25), then Alice (age 30)


# PATTERN: Sort then solve — many problems get easier once sorted
# Example: find the two smallest numbers
numbers = [8, 3, 1, 5, 2]
numbers.sort()
print(numbers[0], numbers[1])  # 1 2  — first two after sorting are smallest


# -------------------------------------------------------------
# GREEDY ALGORITHMS
# -------------------------------------------------------------
# Greedy = make the locally best choice at each step.
# Works when a short-sighted best choice leads to the global best answer.

# Example: can_make_change
# You're a cashier. Customers pay $5, $10, or $20. Item costs $5.
# Return True if you can always make exact change, False if not.

def can_make_change(customers):
    fives = 0
    tens = 0
    for customer in customers:
        if customer == 5:
            fives = fives + 1
        elif customer == 10:
            if fives > 0:
                fives = fives - 1
                tens = tens + 1
            else:
                return False
        elif customer == 20:
            if tens > 0 and fives > 0:    # prefer ten+five over three fives
                tens = tens - 1
                fives = fives - 1
            elif fives >= 3:
                fives = fives - 3
            else:
                return False
    return True

print(can_make_change([5, 5, 5, 10, 20]))   # True
print(can_make_change([5, 5, 10, 10, 20]))  # False

# Key greedy insight: always use a $10 bill for $20 change if you have one.
# Fives are more flexible — save them as long as possible.


# -------------------------------------------------------------
# HEAPS / PRIORITY QUEUES
# -------------------------------------------------------------
# A heap is like an ER waiting room — the most urgent item always comes out first.
# Python's heapq is a MIN-heap: smallest value always comes out first.

import heapq

heap = []
heapq.heappush(heap, 8)
heapq.heappush(heap, 3)
heapq.heappush(heap, 1)
heapq.heappush(heap, 5)

print(heap[0])               # 1 — peek at smallest without removing
print(heapq.heappop(heap))   # 1 — removes and returns smallest
print(heapq.heappop(heap))   # 3
print(heapq.heappop(heap))   # 5
print(heapq.heappop(heap))   # 8

# PATTERN: K smallest numbers
numbers = [8, 3, 1, 9, 4, 7, 2]
heap = []
for number in numbers:
    heapq.heappush(heap, number)
print(heapq.heappop(heap))   # 1
print(heapq.heappop(heap))   # 2
print(heapq.heappop(heap))   # 3

# PATTERN: K largest numbers — negate going in, negate coming out
heap = []
for number in numbers:
    heapq.heappush(heap, -number)
print(-heapq.heappop(heap))  # 9
print(-heapq.heappop(heap))  # 8
print(-heapq.heappop(heap))  # 7

# SHORTCUT: heapq.nsmallest / nlargest (use when you just need the answer)
print(heapq.nsmallest(3, numbers))   # [1, 2, 3]
print(heapq.nlargest(3, numbers))    # [9, 8, 7]

# Use push/pop when you're adding items one at a time (streaming data).
# Use nsmallest/nlargest when you have the full list already.


# -------------------------------------------------------------
# BIG O — COMPLEXITY REASONING
# -------------------------------------------------------------
# Big O describes how your code slows down as input grows.
# You don't calculate it precisely — you recognize the pattern.

# O(1)      — Constant    — same speed always
x = [1, 2, 3]
print(x[0])           # index lookup = O(1)
d = {"a": 1}
print(d["a"])         # dict lookup = O(1)

# O(n)      — Linear     — one pass through the data
numbers = [3, 7, 1, 9, 4]
total = 0
for num in numbers:   # runs n times = O(n)
    total += num

# O(n log n) — Log-linear — sorting
numbers.sort()        # O(n log n) — faster than O(n²), slower than O(n)

# O(n²)     — Quadratic  — loop inside a loop
for i in numbers:
    for j in numbers:  # n × n = O(n²)
        pass

# QUICK MENTAL TEST:
# - One loop             = O(n)
# - Loop inside loop     = O(n²)
# - Dict lookup in loop  = still O(n)  — the loop is O(n), dict step is O(1)
# - .sort() in a loop    = O(n² log n) — red flag, avoid this

# WHY DICTS BEAT LISTS INSIDE LOOPS:
# Searching a list: O(n) — has to check every item
# Searching a dict: O(1) — instant lookup by key
#
# O(n) loop + O(n) list search = O(n²)  ← slow
# O(n) loop + O(1) dict search = O(n)   ← fast  ← prefer this

# COMPLEXITY ORDER (fast → slow):
# O(1) → O(log n) → O(n) → O(n log n) → O(n²)


# =============================================================
# MYSQL CHEAT SHEET
# =============================================================


# -------------------------------------------------------------
# SELECT / WHERE / ORDER BY
# -------------------------------------------------------------
#
# SELECT name, salary
# FROM employees
# WHERE salary > 50000
# ORDER BY salary DESC;
#
# ORDER BY variations:
#   ORDER BY salary ASC          -- smallest first (default)
#   ORDER BY salary DESC         -- largest first
#   ORDER BY department, salary DESC  -- sort by two columns
#   ORDER BY 2 DESC              -- 2 = second column in SELECT (shorthand)
#
# MULTI-LEVEL SORT — chain with commas, left to right, first match wins:
#
# SELECT name FROM students WHERE marks > 75
# ORDER BY RIGHT(name, 3), id ASC;
#
# → sorts by last 3 letters of name first
# → if two names end the same (Bobby, Robby), lower id comes first
#
# You can use any expression in ORDER BY — not just column names:
#   ORDER BY RIGHT(name, 3)         -- sort by last 3 chars
#   ORDER BY LEFT(name, 3)          -- sort by first 3 chars
#   ORDER BY CHAR_LENGTH(name)      -- sort by name length


# -------------------------------------------------------------
# GROUP BY + AGGREGATES + AS
# -------------------------------------------------------------
#
# SELECT department, COUNT(*) AS headcount, AVG(salary) AS avg_salary
# FROM employees
# GROUP BY department;
#
# AS = alias — gives a column a readable name in results
# Aggregate functions: COUNT(*), SUM(col), AVG(col), MAX(col), MIN(col)
#
# ROUNDING AGGREGATE RESULTS:
#
# SELECT country.continent, FLOOR(AVG(city.population))
# FROM city
# JOIN country ON city.countrycode = country.code
# GROUP BY country.continent;
#
# FLOOR(n)  — always round DOWN  (4.9 → 4,  4.1 → 4)
# CEIL(n)   — always round UP    (4.1 → 5,  4.9 → 5)
# ROUND(n)  — round to nearest   (4.4 → 4,  4.5 → 5)
#
# "Rounded down to the nearest integer" = FLOOR() every time.


# -------------------------------------------------------------
# SQL EXECUTION ORDER (important — this explains WHERE vs HAVING)
# -------------------------------------------------------------
#
# 1. FROM        — get the table
# 2. WHERE       — filter individual rows (before grouping)
# 3. GROUP BY    — bundle rows into groups
# 4. HAVING      — filter groups (after grouping — COUNT exists here)
# 5. SELECT      — pick columns
# 6. ORDER BY    — sort
#
# WHERE salary > 40000   -- filters rows before grouping ✓
# HAVING COUNT(*) > 3    -- filters groups after grouping ✓
# WHERE COUNT(*) > 3     -- ✗ won't work — COUNT doesn't exist at WHERE stage


# -------------------------------------------------------------
# JOINS
# -------------------------------------------------------------
#
# INNER JOIN — only rows that match in BOTH tables
#
# SELECT employees.name, departments.dept_name
# FROM employees
# INNER JOIN departments ON employees.dept_id = departments.id;
# → drops any employee with no matching department
#
# LEFT JOIN — all rows from left table, NULL if no match on right
#
# SELECT employees.name, departments.dept_name
# FROM employees
# LEFT JOIN departments ON employees.dept_id = departments.id;
# → keeps all employees, dept_name is NULL if no match
#
# OUTER JOIN variants:
#   LEFT (OUTER) JOIN  — keep all from left
#   RIGHT (OUTER) JOIN — keep all from right
#   FULL (OUTER) JOIN  — keep all from both, NULL where no match
#   (OUTER keyword is optional — LEFT JOIN = LEFT OUTER JOIN)
#
# RANGE JOIN — when there is no shared ID, join on a value range:
#
# SELECT students.name, grades.grade, students.marks
# FROM students
# JOIN grades ON students.marks BETWEEN grades.min_mark AND grades.max_mark;
#
# Use BETWEEN when one table defines bands/tiers and the other has a value
# that falls somewhere inside one of those bands.
# Each row matches exactly one band — no ID column needed.


# -------------------------------------------------------------
# HAVING
# -------------------------------------------------------------
#
# SELECT departments.dept_name, COUNT(*) AS num_of_employees
# FROM employees
# INNER JOIN departments ON employees.dept_id = departments.id
# GROUP BY departments.dept_name
# HAVING COUNT(*) > 1
# ORDER BY COUNT(*) DESC;
#
# → returns only departments with more than 1 employee, largest first


# -------------------------------------------------------------
# SUBQUERIES
# -------------------------------------------------------------
#
# A query inside a query — solve a smaller question first, use the answer.
#
# SELECT name, salary
# FROM employees
# WHERE salary > (SELECT AVG(salary) FROM employees);
#                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
#                inner query runs first, returns one number (e.g. 72000)
#                outer query then uses: WHERE salary > 72000


# -------------------------------------------------------------
# CASE WHEN — CONDITIONAL VALUES IN SQL
# -------------------------------------------------------------
#
# CASE WHEN lets you return different values based on a condition.
# Use it anywhere you'd use a column — SELECT, ORDER BY, WHERE.
#
# IN SELECT — conditional column output:
#
# SELECT
#     CASE WHEN grade < 8 THEN NULL ELSE name END AS name,
#     grade,
#     marks
# FROM students;
# → shows NULL instead of the name when grade < 8
#
# IN ORDER BY — conditional sort logic:
#
# ORDER BY
#     grade DESC,
#     CASE WHEN grade >= 8 THEN name  END ASC,   -- grade 8-10: sort by name
#     CASE WHEN grade < 8  THEN marks END ASC;   -- grade 1-7:  sort by marks
#
# When a CASE in ORDER BY returns NULL (condition didn't match),
# MySQL skips it and falls through to the next sort level.
# This lets you apply different sort rules to different groups of rows.
#
# CASE WHEN syntax:
#   CASE WHEN condition THEN result
#        WHEN condition THEN result
#        ELSE fallback
#   END


# -------------------------------------------------------------
# DISTINCT — FILTER UNIQUE VALUES
# -------------------------------------------------------------
#
# DISTINCT removes duplicate rows from results.
#
# SELECT DISTINCT city FROM station;          -- each city appears once
# SELECT DISTINCT id FROM employees;          -- each id appears once
#
# Combined with WHERE:
# SELECT DISTINCT id FROM employees WHERE id % 2 = 0;
#
# % is modulo — gives the remainder after division.
# Even numbers always have remainder 0 when divided by 2.
# Odd numbers always have remainder 1.
#
#   id % 2 = 0   → even
#   id % 2 = 1   → odd (or: id % 2 != 0)


# -------------------------------------------------------------
# STRING EXTRACTION — RIGHT / LEFT / SUBSTRING
# -------------------------------------------------------------
#
# Pull a piece of a string by position.
#
# RIGHT(col, n)            -- last n characters
# LEFT(col, n)             -- first n characters
# SUBSTRING(col, start, n) -- n characters starting at position start (1-indexed)
#
# Examples on "Stacey":
#   RIGHT("Stacey", 3)        →  cey
#   LEFT("Stacey", 3)         →  Sta
#   SUBSTRING("Stacey", 2, 3) →  tac   (start at position 2, take 3)
#
# Note: SUBSTRING positions start at 1, not 0.
#
# Common use — sort by part of a string:
#   ORDER BY RIGHT(name, 3)       -- sort by last 3 chars
#   ORDER BY LEFT(name, 1)        -- sort by first initial
#   ORDER BY CHAR_LENGTH(name)    -- sort by length


# -------------------------------------------------------------
# STRING PATTERN MATCHING — LIKE AND REGEXP
# -------------------------------------------------------------
#
# LIKE — simple prefix/suffix matching
#
# SELECT city FROM station WHERE city LIKE 'A%';     -- starts with A
# SELECT city FROM station WHERE city LIKE '%ville';  -- ends with ville
# SELECT city FROM station WHERE city LIKE '%oak%';   -- contains oak
#
# %  = any number of characters (zero or more)
# _  = exactly one character
#
# ---
#
# REGEXP — match a type or set of characters (MySQL)
#
# SELECT city FROM station WHERE city REGEXP '^[aeiouAEIOU]';
# → starts with any vowel
#
# SELECT city FROM station WHERE city REGEXP '[aeiouAEIOU]$';
# → ends with any vowel
#
# SELECT DISTINCT city FROM station
# WHERE city REGEXP '^[aeiouAEIOU].*[aeiouAEIOU]$';
# → starts AND ends with a vowel  (common HackerRank combo)
#
# SELECT city FROM station WHERE city REGEXP '^[^aeiouAEIOU]';
# → does NOT start with a vowel  ([^...] = NOT any of these)
#
# REGEXP symbols:
#   ^        start of string
#   $        end of string
#   [aeiou]  any one character from this set
#   [^aeiou] any one character NOT in this set
#   .        any single character
#   .*       any characters in between (zero or more)
#
# RULE: Use LIKE for known prefixes/suffixes.
#       Use REGEXP when matching a type of character (vowel, digit, etc.)
#
# MS SQL equivalent: LIKE with wildcards works the same.
#                    MS SQL does not have REGEXP — use PATINDEX() instead.


# -------------------------------------------------------------
# UNION — STACK TWO QUERY RESULTS INTO ONE LIST
# -------------------------------------------------------------
#
# UNION combines rows from two queries top-to-bottom.
# Think: two spreadsheets stacked, not side-by-side.
#
# UNION vs JOIN:
#   JOIN  = columns side by side  (wider table)
#   UNION = rows top to bottom    (taller table)
#
# SELECT city, CHAR_LENGTH(city) FROM station WHERE state = 'TX'
# UNION
# SELECT city, CHAR_LENGTH(city) FROM station WHERE state = 'CA';
#
# Rules:
#   1. Both queries must return the same number of columns
#   2. Column types must be compatible (text with text, number with number)
#   3. UNION removes duplicates automatically
#      UNION ALL keeps everything including duplicates
#
# UNION — deduplicates:
#   Austin | 6          Austin | 6
#   Austin | 6    →     Phoenix| 7
#   Phoenix| 7
#
# UNION ALL — keeps all rows even if identical
#
# When to use UNION:
#   - Same question asked against two different tables
#   - You need two separate passes (e.g., shortest AND longest city)
#   - Results can't be combined in a single WHERE clause
#
# MySQL gotcha: wrap each query in () when using LIMIT with UNION
#
# (SELECT city FROM station ORDER BY CHAR_LENGTH(city) ASC  LIMIT 1)
# UNION
# (SELECT city FROM station ORDER BY CHAR_LENGTH(city) DESC LIMIT 1);
#
# Without (), MySQL ignores ORDER BY and LIMIT on the individual queries.


# -------------------------------------------------------------
# PATTERN: TOP N + REORDER (subquery required)
# -------------------------------------------------------------
#
# Problem: "Show the top 5 most recent events in ascending order"
# Trick: "most recent" and "ascending" pull opposite directions —
#        you must find the 5 newest first, THEN flip the display order.
#        A single ORDER BY can't do both — wrap in a subquery.
#
# SELECT *
# FROM (
#     SELECT TOP 5 e.title, e.datetime, o.name, o.email_address
#     FROM events e
#     JOIN owners o ON e.email_address = o.email_address
#     ORDER BY e.datetime DESC     -- DESC finds the 5 newest
# ) AS recent_events
# ORDER BY datetime ASC;           -- ASC displays oldest-first among those 5
#
# Two passes:
#   Inner query: "Give me the 5 newest events"   → sorted newest-first
#   Outer query: "Now display those 5 oldest-first"
#
# AS recent_events is required — ALL SQL dialects require an alias on a subquery in FROM.
#
# Reference:
#   TOP 5     = MS SQL syntax (MySQL/PostgreSQL use LIMIT 5)
#   e. / o.   = aliases — shortcuts so SQL knows which table a column comes from
#   JOIN...ON = links two tables by a shared column (here: email_address)


# -------------------------------------------------------------
# DATABASE TYPES — WHEN TO USE WHAT
# -------------------------------------------------------------
#
# Use case clues in the question → best database type
#
# RELATIONAL (SQL) — PostgreSQL, MySQL, MS SQL Server
#   Use when: structured data, complex relationships, ACID transactions
#   Example: payroll system, order management, banking records
#   Query style: JOIN across tables, GROUP BY, aggregates
#
# COLUMNAR / WIDE-COLUMN — Cassandra, HBase
#   Use when: millions of writes per day, query by ID + date range
#   Example: transaction logs, IoT sensor data, clickstream
#   Key insight: define a partition key (customerID) + sort key (date)
#                → all of one customer's data lives together, range queries are instant
#   ← CORRECT ANSWER for: "millions of transactions, query by customerID and date range"
#
# DOCUMENT NoSQL — MongoDB
#   Use when: flexible/nested data, structure varies per record
#   Example: user profiles, product catalogs, CMS content
#   Query style: find by field, no rigid schema required
#
# KEY-VALUE — Redis, DynamoDB
#   Use when: ultra-fast single-key lookups, caching, session storage
#   Example: shopping cart, leaderboard, real-time cache
#   Query style: get/set by exact key only — no range queries
#
# GRAPH — Neo4j
#   Use when: data is about relationships between entities
#   Example: social networks, fraud detection, recommendation engines
#
# FLAT FILE / CSV
#   Use when: one-time export, no queries needed, simple data transfer
#   Eliminated immediately if the question mentions querying or scale
#
# ELIMINATION CHEAT SHEET:
#   "millions of writes" + "query by ID + date range" → Columnar (Cassandra)
#   "complex relationships" / "joins"                 → Relational
#   "flexible structure" / "nested data"              → Document NoSQL
#   "super fast lookup" / "cache"                     → Key-Value
#   "who knows who" / "fraud"                         → Graph
#   "export" / "no queries"                           → Flat file


# =============================================================
# MS SQL vs MySQL — KEY DIFFERENCES
# =============================================================
# HackerRank SQL challenges default to MySQL.
# Everything in the MS SQL section works — except these swap-outs.


# -------------------------------------------------------------
# LIMITING ROWS
# -------------------------------------------------------------
#
# MS SQL:   SELECT TOP 5 * FROM employees ORDER BY salary DESC;
# MySQL:    SELECT * FROM employees ORDER BY salary DESC LIMIT 5;
#
# TOP goes right after SELECT, before columns.
# LIMIT goes at the very end of the query.


# -------------------------------------------------------------
# ORDER BY INSIDE A SUBQUERY
# -------------------------------------------------------------
#
# MS SQL: ORDER BY inside a subquery is valid when paired with TOP.
# MySQL:  ORDER BY inside a subquery without LIMIT is IGNORED.
#         The TOP N + REORDER pattern must be rewritten for MySQL:
#
# MySQL version of "5 most recent events, displayed oldest-first":
#
# SELECT *
# FROM (
#     SELECT e.title, e.datetime, o.name, o.email_address
#     FROM events e
#     JOIN owners o ON e.email_address = o.email_address
#     ORDER BY e.datetime DESC
#     LIMIT 5                      -- LIMIT required or ORDER BY is ignored
# ) AS recent_events
# ORDER BY datetime ASC;
#
# Rule: if you ORDER BY inside a MySQL subquery, always pair it with LIMIT.


# -------------------------------------------------------------
# UNION + LIMIT — WRAP IN PARENTHESES (MySQL quirk)
# -------------------------------------------------------------
#
# When combining UNION with LIMIT, each query must be wrapped in ().
# Without (), MySQL applies LIMIT to the whole UNION, not each piece.
#
# WRONG (MySQL ignores ORDER BY / LIMIT on individual queries):
# SELECT city FROM station ORDER BY CHAR_LENGTH(city) ASC  LIMIT 1
# UNION
# SELECT city FROM station ORDER BY CHAR_LENGTH(city) DESC LIMIT 1;
#
# CORRECT:
# (SELECT city FROM station ORDER BY CHAR_LENGTH(city) ASC  LIMIT 1)
# UNION
# (SELECT city FROM station ORDER BY CHAR_LENGTH(city) DESC LIMIT 1);
#
# MS SQL does not have this restriction.


# -------------------------------------------------------------
# PAGINATION (skip N rows, return next M)
# -------------------------------------------------------------
#
# MS SQL:   SELECT * FROM employees ORDER BY id OFFSET 20 ROWS FETCH NEXT 10 ROWS ONLY;
# MySQL:    SELECT * FROM employees ORDER BY id LIMIT 10 OFFSET 20;
#
# Both skip 20 rows and return the next 10.
# MySQL shorthand: LIMIT 10 OFFSET 20  OR  LIMIT 20, 10  (skip, take)


# -------------------------------------------------------------
# CURRENT DATE / TIME
# -------------------------------------------------------------
#
# MS SQL:   GETDATE()        -- returns current datetime
# MySQL:    NOW()            -- same behavior
#
# SELECT GETDATE();          -- MS SQL
# SELECT NOW();              -- MySQL


# -------------------------------------------------------------
# DATE ARITHMETIC
# -------------------------------------------------------------
#
# Add 7 days to a date:
# MS SQL:   DATEADD(day, 7, hire_date)
# MySQL:    DATE_ADD(hire_date, INTERVAL 7 DAY)
#
# Difference between two dates (in days):
# MS SQL:   DATEDIFF(day, start_date, end_date)
# MySQL:    DATEDIFF(end_date, start_date)      ← argument order is REVERSED


# -------------------------------------------------------------
# STRING LENGTH
# -------------------------------------------------------------
#
# MS SQL:   LEN(name)
# MySQL:    LENGTH(name)     -- counts bytes, not always chars for multi-byte
#           CHAR_LENGTH(name)-- counts characters (safer for unicode)


# -------------------------------------------------------------
# NULL REPLACEMENT
# -------------------------------------------------------------
#
# Return a fallback value when a column is NULL:
# MS SQL:   ISNULL(column, 'fallback')
# MySQL:    IFNULL(column, 'fallback')
#
# COALESCE(column, 'fallback') works in BOTH — safest to use when
# writing queries you might run on either platform.


# -------------------------------------------------------------
# STRING CONCATENATION
# -------------------------------------------------------------
#
# MS SQL:   first_name + ' ' + last_name          -- + operator
# MySQL:    CONCAT(first_name, ' ', last_name)    -- function only
#
# CONCAT() works in both — use it to stay portable.


# -------------------------------------------------------------
# QUOTING COLUMN / TABLE NAMES WITH SPACES
# -------------------------------------------------------------
#
# MS SQL:   [column name]     -- square brackets
# MySQL:    `column name`     -- backticks
#
# Best practice: avoid spaces in names entirely so this never matters.


# -------------------------------------------------------------
# QUICK SWAP CHEAT CARD
# -------------------------------------------------------------
#
# MS SQL                           →  MySQL
# -------                             -----
# TOP N                            →  LIMIT N  (move to end of query)
# ORDER BY inside subquery         →  ORDER BY + LIMIT inside subquery
# UNION with LIMIT (no parens)     →  (query1 LIMIT n) UNION (query2 LIMIT n)
# OFFSET n ROWS FETCH NEXT m ONLY  →  LIMIT m OFFSET n
# GETDATE()                        →  NOW()
# DATEADD(day, n, col)             →  DATE_ADD(col, INTERVAL n DAY)
# DATEDIFF(day, start, end)        →  DATEDIFF(end, start)  ← args flipped
# LEN(col)                         →  LENGTH(col)  or  CHAR_LENGTH(col)
# ISNULL(col, fallback)            →  IFNULL(col, fallback)
# col1 + ' ' + col2                →  CONCAT(col1, ' ', col2)
# [column name]                    →  `column name`


# =============================================================
# BASIC REASONING CHEAT SHEET
# =============================================================


# -------------------------------------------------------------
# TYPE 1: PATTERN RECOGNITION
# -------------------------------------------------------------
#
# Find the rule, then apply it.
#
# 2, 4, 8, 16, ___       → 32    (×2 each time)
# 1, 4, 9, 16, ___       → 25    (squares: 1², 2², 3², 4², 5²)
# A, C, E, G, ___        → I     (skip every other letter)
# 1, 1, 2, 3, 5, 8, ___  → 13    (Fibonacci: add previous two)
#
# How to find the rule:
#   - Write out differences between each pair
#   - Check if it's addition, multiplication, squares, or alternating


# -------------------------------------------------------------
# TYPE 2: LOGICAL DEDUCTION
# -------------------------------------------------------------
#
# "All A are B" does NOT mean "All B are A"
#
# All managers earn > $80k.        "Some engineers know Python."
# Sarah earns $65k.                Alex knows Python.
# → Sarah is NOT a manager. ✓      → Can't determine if Alex is an engineer. ✓
#
# Watch for: "some", "all", "only", "none", "not" — they change everything.
# When unsure: test with a concrete example to check if the logic holds.


# -------------------------------------------------------------
# TYPE 3: WORD PROBLEMS / MATH REASONING
# -------------------------------------------------------------
#
# Rate problems:
#   Speed = Distance ÷ Time
#   Train goes 120 miles in 2 hrs → speed = 60 mph
#   Time to go 300 miles = 300 ÷ 60 = 5 hours
#
# Percentage tricks:
#   "20% discount" → you have 80% left (don't subtract from discounted price)
#   Item costs $80 after 20% discount → $80 = 80% of original
#   Original = 80 ÷ 0.8 = $100
#
# Quick checklist for any reasoning problem:
#   1. Read slowly — tricks hide in "some", "all", "only", "not"
#   2. Sequences — write out differences between each pair
#   3. Logic — use a concrete example to test the rule
#   4. Math — identify: what do I know? what do I need? what connects them?


# =============================================================
# PROMPT ENGINEERING CHEAT SHEET
# =============================================================


# -------------------------------------------------------------
# CORE STRUCTURE OF AN EFFECTIVE PROMPT
# -------------------------------------------------------------
#
# 1. ROLE       — tell the AI who it is
# 2. CONTEXT    — give relevant background
# 3. TASK       — be specific about what you want
# 4. FORMAT     — tell it how to respond
# 5. CONSTRAINTS — set limits (length, tone, what to avoid)


# -------------------------------------------------------------
# WEAK vs STRONG EXAMPLES
# -------------------------------------------------------------
#
# WEAK:
#   "Write an email about the meeting."
#
# STRONG:
#   "You are a professional business writer. Write a concise follow-up
#   email to a client after a 30-minute product demo. The client showed
#   interest in the pricing tier. Tone: friendly but professional.
#   Length: under 150 words. Include a clear call to action."
#
# ---
#
# WEAK:
#   "Fix my code."
#
# STRONG:
#   "You are a Python expert. The following function is supposed to return
#   the most frequent item in a list, but it always returns None. Identify
#   the bug and explain why it happens. Show the corrected version."
#
# ---
#
# WEAK:
#   "Summarize this article."
#
# STRONG:
#   "Summarize the following article in 3 bullet points. Each bullet
#   should be one sentence. Focus on business impact, not technical
#   details. Audience: executive with no technical background."


# -------------------------------------------------------------
# KEY POINTERS
# -------------------------------------------------------------
#
# 1. Be specific about output format
#    → "bullet points", "a table", "JSON", "3 sentences", "step-by-step"
#
# 2. Give an example when possible
#    → "like this: [example]" dramatically improves results
#
# 3. Assign a role
#    → "You are a senior data analyst..." sets expertise and tone
#
# 4. Break complex asks into steps
#    → "First do X, then do Y" beats one vague ask
#
# 5. Say what to avoid
#    → "Do not use jargon", "Do not include an intro or outro"
#
# 6. Add constraints
#    → length, tone, reading level, format all help narrow the output
