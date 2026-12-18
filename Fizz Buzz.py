
class Solution:
    def fizzBuzz(self, n: int) -> list[str]:
        my_arr = []

        for i in range(1, n + 1):
            my_arr.append(str(i))

        for i in range(len(my_arr)):
            num = i + 1

            if num % 3 == 0 and num % 5 == 0:
                my_arr[i] = 'FizzBuzz'
            elif num % 3 == 0:
                my_arr[i] = 'Fizz'
            elif num % 5 == 0:
                my_arr[i] = 'Buzz'

        return my_arr

print(Solution().fizzBuzz(3))
