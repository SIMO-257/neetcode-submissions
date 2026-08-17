class Solution:

    def encode(self, strs: List[str]) -> str:

        ult_string = ""

        for str in strs:
            ult_string += str.replace("#", "##") + " # " 

        return ult_string




    def decode(self, s: str) -> List[str]:


        if s == "":
            return []
            
        string_array = s.split(" # ")[:-1]
        
        return [word.replace("##", "#") for word in string_array]
        # return string_array