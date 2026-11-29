class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        stack = []  # Store indices

        for i in range(len(temperatures)):

            # Current temperature is warmer than previous days
            while stack and temperatures[i] > temperatures[stack[-1]]:

                prev_index = stack.pop()

                # Calculate the number of days to wait
                result[prev_index] = i - prev_index

            # Store current index
            stack.append(i)

        return result