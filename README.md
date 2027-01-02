# DSA Patterns Documentation

Personal learning journal for Data Structures & Algorithms: **patterns first**, then **solved problems**.

## How this repo is organized

```text
patterns/     → How do I think?   (technique docs + templates)
problems/     → What did I solve? (one folder per LeetCode problem)
```

| Pillar | Purpose |
|--------|---------|
| [patterns/](patterns/) | Intuition, ASCII/Mermaid visuals, templates, common mistakes |
| [problems/](problems/) | Solutions grouped by primary topic |

### Learning flow

1. Open a pattern under `patterns/` (README + `template.py`)
2. Solve → put code in `problems/<topic>/NNNN-slug/`
3. Link it from that pattern’s `problems-solved.md`

### Patterns available

| Topic | Start here |
|-------|------------|
| Arrays | [Brute force](patterns/arrays/brute-force/) → [Single pass](patterns/arrays/single-pass/) → [Prefix sum](patterns/arrays/prefix-sum/) |
| Stack | [Basics](patterns/stack/basics/) → [Monotonic stack](patterns/stack/monotonic-stack/) |

### Problems by topic

| Topic | Folder |
|-------|--------|
| Arrays | [problems/arrays/](problems/arrays/) |
| Stack | [problems/stack/](problems/stack/) |
| Linked List | [problems/linked_list/](problems/linked_list/) |
| SQL | [problems/sql/](problems/sql/) |
| Math / DP | [problems/math/](problems/math/) |
| Bit Manipulation | [problems/bit_manipulation/](problems/bit_manipulation/) |

### Conventions

- **One problem → one path** (primary pattern/topic only)
- Problem folders: `problems/<topic>/NNNN-kebab-slug/` (e.g. `problems/stack/0020-valid-parentheses/`)
- Pattern folders store notes + templates; they link to solutions, they don’t duplicate them
- Prefer `template.py` and `problems-solved.md` naming

---

<!---LeetCode Topics Start-->
# LeetCode Topics
## Array
|  |
| ------- |
| [0001-two-sum](problems/arrays/0001-two-sum) |
| [0015-3sum](https://github.com/parthasarathi1823/DSA-patterns-Documentation/tree/master/0015-3sum) |
| [0066-plus-one](problems/arrays/0066-plus-one) |
| [0136-single-number](problems/bit_manipulation/0136-single-number) |
| [0169-majority-element](problems/arrays/0169-majority-element) |
| [0189-rotate-array](https://github.com/parthasarathi1823/DSA-patterns-Documentation/tree/master/0189-rotate-array) |
| [0414-third-maximum-number](problems/arrays/0414-third-maximum-number) |
| [0448-find-all-numbers-disappeared-in-an-array](https://github.com/parthasarathi1823/DSA-patterns-Documentation/tree/master/0448-find-all-numbers-disappeared-in-an-array) |
| [0456-132-pattern](problems/stack/0456-132-pattern) |
| [0485-max-consecutive-ones](problems/arrays/0485-max-consecutive-ones) |
| [0496-next-greater-element-i](problems/stack/0496-next-greater-element-i) |
| [0503-next-greater-element-ii](problems/stack/0503-next-greater-element-ii) |
| [1352-product-of-the-last-k-numbers](https://github.com/parthasarathi1823/DSA-patterns-Documentation/tree/master/1352-product-of-the-last-k-numbers) |
| [1365-how-many-numbers-are-smaller-than-the-current-number](problems/arrays/1365-how-many-numbers-are-smaller-than-the-current-number) |
| [1475-final-prices-with-a-special-discount-in-a-shop](problems/stack/1475-final-prices-with-a-special-discount-in-a-shop) |
## Hash Table
|  |
| ------- |
| [0001-two-sum](problems/arrays/0001-two-sum) |
| [0003-longest-substring-without-repeating-characters](https://github.com/parthasarathi1823/DSA-patterns-Documentation/tree/master/0003-longest-substring-without-repeating-characters) |
| [0169-majority-element](problems/arrays/0169-majority-element) |
| [0448-find-all-numbers-disappeared-in-an-array](https://github.com/parthasarathi1823/DSA-patterns-Documentation/tree/master/0448-find-all-numbers-disappeared-in-an-array) |
| [0496-next-greater-element-i](problems/stack/0496-next-greater-element-i) |
| [1365-how-many-numbers-are-smaller-than-the-current-number](problems/arrays/1365-how-many-numbers-are-smaller-than-the-current-number) |
| [1796-second-largest-digit-in-a-string](https://github.com/parthasarathi1823/DSA-patterns-Documentation/tree/master/1796-second-largest-digit-in-a-string) |
## Stack
|  |
| ------- |
| [0020-valid-parentheses](problems/stack/0020-valid-parentheses) |
| [0155-min-stack](problems/stack/0155-min-stack) |
| [0402-remove-k-digits](problems/stack/0402-remove-k-digits) |
| [0456-132-pattern](problems/stack/0456-132-pattern) |
| [0496-next-greater-element-i](problems/stack/0496-next-greater-element-i) |
| [0503-next-greater-element-ii](problems/stack/0503-next-greater-element-ii) |
| [0901-online-stock-span](problems/stack/0901-online-stock-span) |
| [1475-final-prices-with-a-special-discount-in-a-shop](problems/stack/1475-final-prices-with-a-special-discount-in-a-shop) |
| [1544-make-the-string-great](problems/stack/1544-make-the-string-great) |
| [3174-clear-digits](problems/stack/3174-clear-digits) |
## Monotonic Stack
|  |
| ------- |
| [0402-remove-k-digits](problems/stack/0402-remove-k-digits) |
| [0456-132-pattern](problems/stack/0456-132-pattern) |
| [0496-next-greater-element-i](problems/stack/0496-next-greater-element-i) |
| [0503-next-greater-element-ii](problems/stack/0503-next-greater-element-ii) |
| [0901-online-stock-span](problems/stack/0901-online-stock-span) |
| [1475-final-prices-with-a-special-discount-in-a-shop](problems/stack/1475-final-prices-with-a-special-discount-in-a-shop) |
## String
|  |
| ------- |
| [0003-longest-substring-without-repeating-characters](https://github.com/parthasarathi1823/DSA-patterns-Documentation/tree/master/0003-longest-substring-without-repeating-characters) |
| [0020-valid-parentheses](problems/stack/0020-valid-parentheses) |
| [0028-find-the-index-of-the-first-occurrence-in-a-string](problems/arrays/0028-find-the-index-of-the-first-occurrence-in-a-string) |
| [0043-multiply-strings](https://github.com/parthasarathi1823/DSA-patterns-Documentation/tree/master/0043-multiply-strings) |
| [0058-length-of-last-word](problems/arrays/0058-length-of-last-word) |
| [0168-excel-sheet-column-title](https://github.com/parthasarathi1823/DSA-patterns-Documentation/tree/master/0168-excel-sheet-column-title) |
| [0402-remove-k-digits](problems/stack/0402-remove-k-digits) |
| [1544-make-the-string-great](problems/stack/1544-make-the-string-great) |
| [1796-second-largest-digit-in-a-string](https://github.com/parthasarathi1823/DSA-patterns-Documentation/tree/master/1796-second-largest-digit-in-a-string) |
| [3174-clear-digits](problems/stack/3174-clear-digits) |
## Linked List
|  |
| ------- |
| [0019-remove-nth-node-from-end-of-list](problems/linked_list/0019-remove-nth-node-from-end-of-list) |
| [0092-reverse-linked-list-ii](problems/linked_list/0092-reverse-linked-list-ii) |
| [0206-reverse-linked-list](problems/linked_list/0206-reverse-linked-list) |
## Two Pointers
|  |
| ------- |
| [0015-3sum](https://github.com/parthasarathi1823/DSA-patterns-Documentation/tree/master/0015-3sum) |
| [0019-remove-nth-node-from-end-of-list](problems/linked_list/0019-remove-nth-node-from-end-of-list) |
| [0028-find-the-index-of-the-first-occurrence-in-a-string](problems/arrays/0028-find-the-index-of-the-first-occurrence-in-a-string) |
| [0189-rotate-array](https://github.com/parthasarathi1823/DSA-patterns-Documentation/tree/master/0189-rotate-array) |
## Recursion
|  |
| ------- |
| [0050-powx-n](https://github.com/parthasarathi1823/DSA-patterns-Documentation/tree/master/0050-powx-n) |
| [0206-reverse-linked-list](problems/linked_list/0206-reverse-linked-list) |
| [0231-power-of-two](https://github.com/parthasarathi1823/DSA-patterns-Documentation/tree/master/0231-power-of-two) |
## Greedy
|  |
| ------- |
| [0402-remove-k-digits](problems/stack/0402-remove-k-digits) |
## Math
|  |
| ------- |
| [0009-palindrome-number](problems/arrays/0009-palindrome-number) |
| [0043-multiply-strings](https://github.com/parthasarathi1823/DSA-patterns-Documentation/tree/master/0043-multiply-strings) |
| [0050-powx-n](https://github.com/parthasarathi1823/DSA-patterns-Documentation/tree/master/0050-powx-n) |
| [0066-plus-one](problems/arrays/0066-plus-one) |
| [0070-climbing-stairs](problems/math/0070-climbing-stairs) |
| [0168-excel-sheet-column-title](https://github.com/parthasarathi1823/DSA-patterns-Documentation/tree/master/0168-excel-sheet-column-title) |
| [0189-rotate-array](https://github.com/parthasarathi1823/DSA-patterns-Documentation/tree/master/0189-rotate-array) |
| [0231-power-of-two](https://github.com/parthasarathi1823/DSA-patterns-Documentation/tree/master/0231-power-of-two) |
| [1352-product-of-the-last-k-numbers](https://github.com/parthasarathi1823/DSA-patterns-Documentation/tree/master/1352-product-of-the-last-k-numbers) |
| [1486-xor-operation-in-an-array](https://github.com/parthasarathi1823/DSA-patterns-Documentation/tree/master/1486-xor-operation-in-an-array) |
## Binary Search
|  |
| ------- |
| [0456-132-pattern](problems/stack/0456-132-pattern) |
## Ordered Set
|  |
| ------- |
| [0456-132-pattern](problems/stack/0456-132-pattern) |
## Design
|  |
| ------- |
| [0155-min-stack](problems/stack/0155-min-stack) |
| [0901-online-stock-span](problems/stack/0901-online-stock-span) |
| [1352-product-of-the-last-k-numbers](https://github.com/parthasarathi1823/DSA-patterns-Documentation/tree/master/1352-product-of-the-last-k-numbers) |
## String Matching
|  |
| ------- |
| [0028-find-the-index-of-the-first-occurrence-in-a-string](problems/arrays/0028-find-the-index-of-the-first-occurrence-in-a-string) |
## Divide and Conquer
|  |
| ------- |
| [0169-majority-element](problems/arrays/0169-majority-element) |
## Sorting
|  |
| ------- |
| [0015-3sum](https://github.com/parthasarathi1823/DSA-patterns-Documentation/tree/master/0015-3sum) |
| [0169-majority-element](problems/arrays/0169-majority-element) |
| [1365-how-many-numbers-are-smaller-than-the-current-number](problems/arrays/1365-how-many-numbers-are-smaller-than-the-current-number) |
## Counting
|  |
| ------- |
| [0169-majority-element](problems/arrays/0169-majority-element) |
## Boyer–Moore Majority Vote Algorithm
|  |
| ------- |
| [0169-majority-element](problems/arrays/0169-majority-element) |
## Database
|  |
| ------- |
| [0175-combine-two-tables](problems/sql/0175-combine-two-tables) |
| [0577-employee-bonus](problems/sql/0577-employee-bonus) |
| [0595-big-countries](problems/sql/0595-big-countries) |
## Data Stream
|  |
| ------- |
| [0901-online-stock-span](problems/stack/0901-online-stock-span) |
| [1352-product-of-the-last-k-numbers](https://github.com/parthasarathi1823/DSA-patterns-Documentation/tree/master/1352-product-of-the-last-k-numbers) |
## Dynamic Programming
|  |
| ------- |
| [0070-climbing-stairs](problems/math/0070-climbing-stairs) |
## Memoization
|  |
| ------- |
| [0070-climbing-stairs](problems/math/0070-climbing-stairs) |
## Bit Manipulation
|  |
| ------- |
| [0136-single-number](problems/bit_manipulation/0136-single-number) |
| [0231-power-of-two](https://github.com/parthasarathi1823/DSA-patterns-Documentation/tree/master/0231-power-of-two) |
| [1486-xor-operation-in-an-array](https://github.com/parthasarathi1823/DSA-patterns-Documentation/tree/master/1486-xor-operation-in-an-array) |
## Counting Sort
|  |
| ------- |
| [1365-how-many-numbers-are-smaller-than-the-current-number](problems/arrays/1365-how-many-numbers-are-smaller-than-the-current-number) |
## Simulation
|  |
| ------- |
| [0043-multiply-strings](https://github.com/parthasarathi1823/DSA-patterns-Documentation/tree/master/0043-multiply-strings) |
| [3174-clear-digits](problems/stack/3174-clear-digits) |
## Prefix Sum
|  |
| ------- |
| [1352-product-of-the-last-k-numbers](https://github.com/parthasarathi1823/DSA-patterns-Documentation/tree/master/1352-product-of-the-last-k-numbers) |
## Sliding Window
|  |
| ------- |
| [0003-longest-substring-without-repeating-characters](https://github.com/parthasarathi1823/DSA-patterns-Documentation/tree/master/0003-longest-substring-without-repeating-characters) |
<!---LeetCode Topics End-->

<!-- DSA-GRINDHUB:START -->

## 📊 Progress

**Total Solved: 1**

| Topic | Solved |
| --- | ---: |
| Other | 1 |

## Other

<!-- DSA-GRINDHUB:ENTRY %7B%22platform%22%3A%22leetcode%22%2C%22problemIdentifier%22%3A%22101196%22%2C%22topic%22%3A%22Other%22%7D -->
- [Difference Between Peaks and Valleys](https://leetcode.com/problems/difference-between-peaks-and-valleys/)

<!-- DSA-GRINDHUB:END -->
