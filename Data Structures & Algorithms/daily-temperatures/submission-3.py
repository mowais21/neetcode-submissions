class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # temperatures[i] = temperature on the ith day
        # return results, 
        # where results[i] = [j - i] such that temperature[j] > temperature [i], j > i, min(j)
        # else results[i] = 0

        # idea: use pre-computed results, working backwards from the rightmost end
        # for i,j if temperatures[i] < temperatures[j] then results[i] = 1
        # otherwise, we can skip forward j until we reach out of bounds or reach a higher number 

        results = [0] * len(temperatures)

        # i = 2nd last index to 0, going back by 1 step
        for i in range(len(temperatures)-2, -1, -1):
            # print("i: ", i, ", curr: ", temperatures[i])
            # j starts from the next index, all the way to end of the array
            j = i + 1

            # until we reach the end of loop
            while j < len(temperatures) and temperatures[j] <= temperatures[i]:
                if results[j] == 0:
                    j = len(temperatures)
                    break
                j += results[j]
   
            if j < len(temperatures):
                results[i] = j - i

        return results

