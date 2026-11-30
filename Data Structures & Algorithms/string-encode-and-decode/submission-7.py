class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""

        for string in strs:
            l = len(string)
            encoded_str = encoded_str + f'{l}' + '#'
            for char in string:
                encoded_str = encoded_str + char
        
        return encoded_str

    def decode(self, s: str) -> List[str]:
        decoded_list = []
        j = 0

        while j < len(s):
            i = j
            while s[j] != "#":
                j += 1

            len_of_string = int(s[i:j])
            start = j + 1
            end = start + len_of_string

            decoded_list.append(s[start:end])
            j = end

        return decoded_list