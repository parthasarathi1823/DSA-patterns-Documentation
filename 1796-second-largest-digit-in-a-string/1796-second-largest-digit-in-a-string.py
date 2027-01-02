class Solution:
    def secondHighest(self, s: str) -> int:
        largest = -1
        secondLargest = -1

        for c in s:
            if not ('0' <= c <= '9'):
                continue

            value = int(c)

            if value > largest:
                secondLargest = largest
                largest = value

            elif value < largest and value > secondLargest:
                secondLargest = value

        return secondLargest