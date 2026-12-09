class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #complement, target - num = complement. if complement in hashmap, return complement
        #each iteration we are looking for the complement. if it doesnt exist, we add the current number to the dictionary
        #if the next iteration complement value shows up in the dictionary, 
        #that dictionary value is the smaller number, while the current is bigger.

        complement = 0
        dictionary = {}

        for i in range(len(nums)):

            complement = target - nums[i]
            
            if complement in dictionary:
                return [dictionary[complement], i]
            else:
                dictionary[nums[i]] = i