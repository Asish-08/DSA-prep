# Last updated: 12/16/2026, 5:57:34 PM
1class Solution:
2    def fizzBuzz(self, n: int) -> list[str]:
3        answer=[]
4        for i in range(1,n+1):
5            if i%3==0 and i%5==0:
6                answer.append("FizzBuzz")
7            elif i%3==0:
8                answer.append("Fizz")
9            elif i%5==0:
10                answer.append("Buzz")
11            else:
12                answer.append(str(i))
13        return answer
14            
15