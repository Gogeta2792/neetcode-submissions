class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""

        for word in strs:
            encoded_str += str(len(word)) + "#" + word
        
        return encoded_str

    def decode(self, s: str) -> List[str]:
        decoded_strs = []
        l, r = 0, 0

        while r < len(s):
            while s[r] != "#":
                r += 1
            
            length = int(s[l:r])
            l = r + 1
            r += length + 1

            decoded_strs.append(s[l:r])
            l = r
        
        return decoded_strs