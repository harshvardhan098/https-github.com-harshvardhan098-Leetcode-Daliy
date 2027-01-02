class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        largest = -1
        second = -1

        for ch in s:
            if ch.isdigit():
                num = int(ch)
                if num > largest:
                    second = largest
                    largest = num
                elif num != largest and num > second:
                    second = num

        return second
               
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna