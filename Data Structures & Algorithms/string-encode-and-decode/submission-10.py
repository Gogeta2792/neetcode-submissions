class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""

        for word in strs:
            length = str(len(word))
            encoded_string += length + "#" + word
        
        return encoded_string

    def decode(self, s: str) -> List[str]:
        decoded_strings = []

        i, j = 0, 0
        while i < len(s):
            while s[j] != "#":
                j += 1
            length = int(s[i:j])
            i = j + 1
            j += length + 1
            decoded_strings.append(s[i:j])
            i = j
        
        return decoded_strings