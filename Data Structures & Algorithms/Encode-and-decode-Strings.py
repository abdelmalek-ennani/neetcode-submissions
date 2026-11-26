    def encode(self, strs: List[str]) -> str:
        # we gonna add sign to indicate the first and the last of the string
        # we gonna gige a special char to space or between element of list
        encoded_string = ""
        for s in strs:
           encoded_string += s.replace('', chr(256)) + chr(257) 
        return encoded_string

    def decode(self, s: str) -> List[str]:
        return s.replace(chr(256), "").split(chr(257))[:-1]


# I used the chr (256 , 257) because in the instructions we have string to have avalaible chars between (0-256) in ascii code
