class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #group them by the number of chracters first
        #the ngroup them by the number of appearance of the characters in each subgroup
        #iterate through each index of the array, getting the length of each string
        #
        #sort each string and group them with a hashmap, putting the index as the value,
        #and the sorted string as the key
        #then iterate through the hasmap to get the key as a substring

        dictionary = {}
        result = []

        for index in range(len(strs)):
            #strs[i] returns the string, so sort this string
            key = "".join(sorted(strs[index]))

            if key in dictionary:
                dictionary[key].append(strs[index])
            else:
                dictionary[key] = [strs[index]]

        for group in dictionary.values():
            result.append(group)
        
        return result
        