class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        total = {}
        result = []
        for str in strs :

            map_str = {}

            for letter in str :
                if letter in map_str:
                    map_str[letter] += 1
                else:
                    map_str[letter] = 1

            map_str = tuple(sorted(map_str.items()))

            if map_str in total.keys():
                total[map_str].append(str)
            else:
                total[map_str] = [str]

        
        return list(total.values())

                