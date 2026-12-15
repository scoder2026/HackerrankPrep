"""Practice problems data — injected as JSON into the HTML."""

PROBLEMS = {
  "variables": [
    {"type":"code","q":"Print the data type of 42.","starter":"print(type(42))","expected":"<class 'int'>","hint":"Use type() wrapped in print()"},
    {"type":"code","q":"Create x = 9.5 and print its type.","starter":"x = 9.5\nprint(type(x))","expected":"<class 'float'>","hint":"Assign then print(type(x))"},
    {"type":"code","q":"Print the sum of 3 + 7.","starter":"print(3 + 7)","expected":"10","hint":"Just print(3 + 7)"},
  ],
  "if-elif-else": [
    {"type":"code","q":"score = 85. Print 'B' if >= 80, else 'C'.","starter":"score = 85\n# your code here","expected":"B","hint":"if score >= 80: print('B')"},
    {"type":"code","q":"x = 5. Print 'big' if > 10, 'med' if > 3, else 'small'.","starter":"x = 5\n# your code here","expected":"med","hint":"Use if/elif/else"},
    {"type":"code","q":"n = -3. Print 'neg', 'zero', or 'pos'.","starter":"n = -3\n# your code here","expected":"neg","hint":"if n < 0: print('neg')"},
  ],
  "for-loops": [
    {"type":"code","q":"Print numbers 1 to 5, one per line.","starter":"for i in range(1, 6):\n    pass","expected":"1\n2\n3\n4\n5","hint":"range(1, 6) gives 1,2,3,4,5"},
    {"type":"code","q":"Print each fruit in ['apple','banana','cherry'].","starter":"fruits = ['apple','banana','cherry']\n# your code here","expected":"apple\nbanana\ncherry","hint":"for fruit in fruits: print(fruit)"},
    {"type":"code","q":"Print squares of 1-4 (1, 4, 9, 16).","starter":"for i in range(1, 5):\n    pass","expected":"1\n4\n9\n16","hint":"print(i ** 2) or print(i * i)"},
  ],
  "functions": [
    {"type":"code","q":"Write add(a, b) that returns a+b. Print add(3, 4).","starter":"def add(a, b):\n    pass\n\nprint(add(3, 4))","expected":"7","hint":"return a + b"},
    {"type":"code","q":"Write double(n) that returns n*2. Print double(7).","starter":"def double(n):\n    pass\n\nprint(double(7))","expected":"14","hint":"return n * 2"},
    {"type":"code","q":"Write is_even(n) that returns True if even. Print is_even(4).","starter":"def is_even(n):\n    pass\n\nprint(is_even(4))","expected":"True","hint":"return n % 2 == 0"},
  ],
  "lists": [
    {"type":"code","q":"Start with [1,2,3]. Append 4, then print the list.","starter":"numbers = [1, 2, 3]\n# append 4\nprint(numbers)","expected":"[1, 2, 3, 4]","hint":"numbers.append(4)"},
    {"type":"code","q":"Print the last item of [5, 10, 15, 20].","starter":"nums = [5, 10, 15, 20]\nprint(nums[-1])","expected":"20","hint":"Use index -1 for the last item"},
    {"type":"code","q":"Print the length of ['a','b','c','d','e'].","starter":"letters = ['a','b','c','d','e']\nprint(len(letters))","expected":"5","hint":"len() counts items"},
  ],
  "dictionaries": [
    {"type":"code","q":"Create person = {'name':'Alex','age':25}. Print the name.","starter":"person = {'name': 'Alex', 'age': 25}\nprint(person['name'])","expected":"Alex","hint":"person['name']"},
    {"type":"code","q":"Count occurrences in ['a','b','a','c','a']. Print counts dict.","starter":"letters = ['a','b','a','c','a']\ncounts = {}\nfor l in letters:\n    counts[l] = counts.get(l, 0) + 1\nprint(counts)","expected":"{'a': 3, 'b': 1, 'c': 1}","hint":"Use counts.get(l, 0) + 1"},
    {"type":"code","q":"Loop over {'x':1,'y':2} and print each key: value pair.","starter":"d = {'x': 1, 'y': 2}\nfor k, v in d.items():\n    print(k, ':', v)","expected":"x : 1\ny : 2","hint":"Use d.items()"},
  ],
  "strings": [
    {"type":"code","q":"Reverse the string 'hello' using slice notation.","starter":"s = 'hello'\nprint(s[::-1])","expected":"olleh","hint":"s[::-1] reverses any string"},
    {"type":"code","q":"Print 'hello world' in title case.","starter":"s = 'hello world'\nprint(s.title())","expected":"Hello World","hint":"Use .title()"},
    {"type":"code","q":"Count how many times 'l' appears in 'hello world'.","starter":"s = 'hello world'\nprint(s.count('l'))","expected":"3","hint":"Use .count()"},
  ],
  "tuples-zip": [
    {"type":"code","q":"Print the result of list(zip('abc', 'xyz')).","starter":"print(list(zip('abc', 'xyz')))","expected":"[('a', 'x'), ('b', 'y'), ('c', 'z')]","hint":"zip pairs elements by position"},
    {"type":"code","q":"Create tuple t = (10, 20, 30). Print t[1].","starter":"t = (10, 20, 30)\nprint(t[1])","expected":"20","hint":"Index 1 is the second item"},
    {"type":"code","q":"Zip [1,2,3] with ['a','b','c'] and print each pair.","starter":"for num, letter in zip([1,2,3], ['a','b','c']):\n    print(num, letter)","expected":"1 a\n2 b\n3 c","hint":"Unpack pairs with for num, letter in zip(...)"},
  ],
  "list---sliding-window": [
    {"type":"code","q":"Convert 'hello' to a list using list(). Print the result.","starter":"print(list('hello'))","expected":"['h', 'e', 'l', 'l', 'o']","hint":"list('hello') splits into individual chars"},
    {"type":"code","q":"Turn 'stacey' into a list, capitalise index 0, rejoin and print.","starter":"chars = list('stacey')\nchars[0] = 'S'\nprint(''.join(chars))","expected":"Stacey","hint":"list(), modify, then ''.join()"},
    {"type":"code","q":"Count overlapping 'ab' in 'ababab' (answer: 3).","starter":"s = 'ababab'\ncount = 0\nstart = 0\nwhile True:\n    pos = s.find('ab', start)\n    if pos == -1:\n        break\n    count += 1\n    start = pos + 1\nprint(count)","expected":"3","hint":"Move start by 1 (not 2) to catch overlaps"},
  ],
  "while-true-break": [
    {"type":"code","q":"Count how many times 'a' appears in 'banana' using find() + while True.","starter":"s = 'banana'\ncount = 0\nstart = 0\nwhile True:\n    pos = s.find('a', start)\n    if pos == -1:\n        break\n    count += 1\n    start = pos + 1\nprint(count)","expected":"3","hint":"find() returns -1 when not found — use that as the break condition"},
    {"type":"code","q":"Start x=1. Double x until x > 100. Print x.","starter":"x = 1\nwhile True:\n    x = x * 2\n    if x > 100:\n        break\nprint(x)","expected":"128","hint":"Double x, then check if > 100, then break"},
  ],
  "odd-even": [
    {"type":"code","q":"Print 'even' or 'odd' for n = 7.","starter":"n = 7\nif n % 2 == 0:\n    print('even')\nelse:\n    print('odd')","expected":"odd","hint":"% 2 == 0 means even"},
    {"type":"code","q":"Print all even numbers from 1 to 10 (one per line).","starter":"for i in range(1, 11):\n    if i % 2 == 0:\n        print(i)","expected":"2\n4\n6\n8\n10","hint":"Filter with if i % 2 == 0"},
  ],
  "division-operators": [
    {"type":"code","q":"Print the result of 17 // 5.","starter":"print(17 // 5)","expected":"3","hint":"// is floor division — drops the remainder"},
    {"type":"code","q":"Print the remainder of 17 % 5.","starter":"print(17 % 5)","expected":"2","hint":"% returns the remainder"},
    {"type":"code","q":"Print the result of 7 / 2.","starter":"print(7 / 2)","expected":"3.5","hint":"/ always returns a float"},
  ],
  "sorting": [
    {"type":"code","q":"Sort [5,2,8,1,9] and print it.","starter":"nums = [5,2,8,1,9]\nnums.sort()\nprint(nums)","expected":"[1, 2, 5, 8, 9]","hint":".sort() modifies the list in place"},
    {"type":"code","q":"Sort ['banana','apple','cherry'] alphabetically and print.","starter":"words = ['banana','apple','cherry']\nwords.sort()\nprint(words)","expected":"['apple', 'banana', 'cherry']","hint":".sort() works on strings too"},
    {"type":"code","q":"Sort ['fig','banana','kiwi','apple'] by length and print.","starter":"words = ['fig','banana','kiwi','apple']\nwords.sort(key=len)\nprint(words)","expected":"['fig', 'kiwi', 'apple', 'banana']","hint":"Use key=len"},
  ],
  "pattern-string-compression-run-length-encoding-": [
    {"type":"mc","q":"What does 'aabccc' compress to using run-length encoding?","options":["a2bc3","aabccc","2a1b3c","a2b1c3"],"correct":0,"hint":"Count consecutive runs: aa=a2, b=b, ccc=c3","explanation":"aa→a2, b stays b (count 1 not shown), ccc→c3 = 'a2bc3'"},
    {"type":"mc","q":"Why does the compression loop start at index 1, not 0?","options":["To compare s[i] with s[i-1] (the previous char)","Strings are 1-indexed","To skip the first character","range() starts at 1 by default"],"correct":0,"hint":"Look at the condition inside the loop","explanation":"The loop checks s[i] == s[i-1], so index 0 is needed as the lookback — the loop starts at 1."},
  ],
  "pattern-hashmap-find-first-duplicate": [
    {"type":"code","q":"Find the first duplicate in [2,3,5,3,7,2]. Print it.","starter":"def first_dup(nums):\n    seen = {}\n    for n in nums:\n        if n in seen:\n            return n\n        seen[n] = True\n    return -1\n\nprint(first_dup([2,3,5,3,7,2]))","expected":"3","hint":"Use a dict to track what you've seen"},
  ],
  "pattern-hashmap-find-most-frequent": [
    {"type":"code","q":"Find the most frequent item in ['a','b','a','c','a']. Print it.","starter":"items = ['a','b','a','c','a']\ncounts = {}\nfor item in items:\n    counts[item] = counts.get(item, 0) + 1\nprint(max(counts, key=counts.get))","expected":"a","hint":"Count with a dict, then use max() with key=counts.get"},
  ],
  "select-where-order-by": [
    {"type":"mc","q":"Which ORDER BY clause sorts by the last 3 characters of a name?","options":["ORDER BY RIGHT(name, 3)","ORDER BY name DESC","ORDER BY LEFT(name, 3)","ORDER BY SUBSTR(name, -3)"],"correct":0,"hint":"RIGHT(col, n) returns the last n characters","explanation":"RIGHT(name, 3) extracts the last 3 chars, which can then be sorted alphabetically."},
    {"type":"mc","q":"What does ORDER BY salary DESC do?","options":["Sorts largest salary first","Sorts smallest salary first","Removes duplicate salaries","Filters out NULL salaries"],"correct":0,"hint":"DESC = descending = largest first","explanation":"DESC sorts in descending order — highest value comes first."},
  ],
  "sql-execution-order-important-this-explains-where-vs-having-": [
    {"type":"mc","q":"Why can't you use COUNT(*) in a WHERE clause?","options":["COUNT doesn't exist yet at the WHERE stage — grouping hasn't happened","WHERE doesn't support aggregate functions","COUNT requires a column alias first","WHERE runs after SELECT"],"correct":0,"hint":"Think about the 6-step execution order","explanation":"WHERE filters rows BEFORE GROUP BY runs, so COUNT(*) hasn't been calculated yet. Use HAVING instead."},
    {"type":"mc","q":"Which runs first: WHERE or HAVING?","options":["WHERE runs first","HAVING runs first","They run at the same time","It depends on the database"],"correct":0,"hint":"FROM → WHERE → GROUP BY → HAVING","explanation":"WHERE filters individual rows (step 2). HAVING filters groups (step 4), after GROUP BY."},
  ],
  "joins": [
    {"type":"mc","q":"INNER JOIN vs LEFT JOIN — what's the key difference?","options":["INNER JOIN drops non-matching rows; LEFT JOIN keeps all rows from the left table","LEFT JOIN drops non-matching rows; INNER JOIN keeps all rows","They are identical","INNER JOIN is faster, LEFT JOIN is slower"],"correct":0,"hint":"What happens when no match is found on the right?","explanation":"INNER JOIN only returns rows with a match in BOTH tables. LEFT JOIN keeps all left-table rows and puts NULL where there's no right-table match."},
    {"type":"mc","q":"When do you use a RANGE JOIN (BETWEEN)?","options":["When there's no shared ID column — you join on a value falling within a range","When you want to join more than 2 tables","When matching on multiple columns","When the tables have duplicate rows"],"correct":0,"hint":"Think: grades table with min_mark and max_mark","explanation":"A range join matches rows where a value falls inside a band, e.g. marks BETWEEN min_mark AND max_mark."},
  ],
  "union-stack-two-query-results-into-one-list": [
    {"type":"mc","q":"UNION vs JOIN — what's the difference?","options":["UNION stacks rows top-to-bottom; JOIN adds columns side-by-side","JOIN stacks rows; UNION adds columns","They do the same thing","UNION only works with identical tables"],"correct":0,"hint":"Think: taller table vs wider table","explanation":"UNION combines rows vertically (more rows, same columns). JOIN combines columns horizontally (more columns, same rows)."},
    {"type":"mc","q":"What does UNION ALL do differently from UNION?","options":["Keeps duplicate rows; UNION removes them","Removes duplicates; UNION keeps them","Runs faster but returns fewer rows","Works across different databases"],"correct":0,"hint":"UNION deduplicates; UNION ALL does not","explanation":"UNION removes duplicate rows automatically. UNION ALL keeps everything, including identical rows from both queries."},
  ],
  "big-o-complexity-reasoning": [
    {"type":"mc","q":"What is the Big O of a loop inside a loop?","options":["O(n²)","O(n)","O(log n)","O(n log n)"],"correct":0,"hint":"n × n = ?","explanation":"A nested loop runs n × n times in the worst case, giving O(n²) — quadratic time."},
    {"type":"mc","q":"Why is a dict lookup faster than searching a list inside a loop?","options":["Dict lookup is O(1); list search is O(n) — so dict loop = O(n), list loop = O(n²)","Lists are always faster","Dicts sort automatically","Lists use more memory"],"correct":0,"hint":"What is the complexity of 'in' for each?","explanation":"'key in dict' is O(1). 'item in list' is O(n). Inside a loop: O(n)*O(1)=O(n) vs O(n)*O(n)=O(n²)."},
  ],
}
