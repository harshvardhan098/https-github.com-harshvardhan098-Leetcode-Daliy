class Solution(object):

  def addDigits(self, num):
    while num >= 10:
      add = 0
      while num > 0:
        add += num % 10
        num //= 10
      num = add
    return num
# class Solution(object):
#     def addDigits(self, num):
#         """
#         :type num: int
#         :rtype: int
#         """
#         l=len(str(num))
#         if num == 0:
#              return 0
#         elif num < 9:
#             return num
#         else:
#             add=0
#             for i in range(l):
#                 dig=num%10
#                 add=add+dig
#                 num=num//10
#         return addDigits(self.add)
# class Solution(object):
#     def addDigits(self, num):
#         """
#         :type num: int
#         :rtype: int
#         """
#         l=len(str(num))
#         if num == 0:
#              return 0
#         elif num < 9:
#             return num
#         else:
#             add=0
#             for i in range(l):
#                 dig=num%10
#                 add=add+dig
#                 num=num//10
#         return addDigits(self.add)
                 

        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna