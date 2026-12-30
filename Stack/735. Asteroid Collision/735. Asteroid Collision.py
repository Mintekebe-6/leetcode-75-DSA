class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack = []
        for asteroid in asteroids:
            alive = True
            while alive and asteroid < 0 and stack and stack[-1] > 0:
                if stack[-1] < -asteroid:
                    stack.pop()
                elif stack[-1] == -asteroid:
                    stack.pop()
                    alive = False
                else:
                    alive = False
            if alive:
                stack.append(asteroid)
        return stack

solution = Solution()
print(solution.asteroidCollision([5,10,-5]))     # Output: [5, 10]
print(solution.asteroidCollision([8,-8]))        # Output: []
print(solution.asteroidCollision([10,2,-5]))     # Output: [10]
print(solution.asteroidCollision([3,5,-6,2,-1,4]))  # Output: [-6, 2, 4]
