class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        #inituition:
        #iterate through the list, each item becomes a key, defaulted at 1 as frequency value
        #then iterate through the map and return top 2, this then needs to be sorted

        dictionary = defaultdict(int)

        for number in nums:
            dictionary[number] += 1
        
        sorted_keys = sorted(dictionary, key=dictionary.get)

        return sorted_keys[-k:] #last k numbers
