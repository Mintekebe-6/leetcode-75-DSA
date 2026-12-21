class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        output=[]
        maximum=max(candies)
        for i in range(0,len(candies)):
            if ((extraCandies + candies[i]) >= maximum):
                output.append(True)
            else:
                output.append(False)
        return output

solution = Solution()
print(solution.kidsWithCandies([2,3,5,1,3], 3)) 
print(solution.kidsWithCandies([4,2,1,1,2], 1))
         