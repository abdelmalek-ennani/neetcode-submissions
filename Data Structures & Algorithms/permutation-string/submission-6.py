class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_ln = len(s1)
        s2_ln = len(s2)

        if s1_ln > s2_ln:
            return False

        seen = Counter(s1)
        window = Counter(s2[:s1_ln])

        if seen == window:
            return True

        for right in range(s1_ln, s2_ln):
            # Remove the character leaving the window
            left_char = s2[right - s1_ln]
            window[left_char] -= 1

            if window[left_char] == 0:
                del window[left_char]

            # Add the new character
            # Counter, it automatically returns 0 instead of raising a KeyError.
            window[s2[right]] += 1

            if seen == window:
                return True

        return False