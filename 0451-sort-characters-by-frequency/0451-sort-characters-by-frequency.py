class Solution(object):
    def frequencySort(self, s):
        freq = {}
        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1
        chars = sorted(freq, key = lambda ch : freq[ch], reverse = True)
        result = ""
        for ch in chars:
            result += ch * freq[ch]
        return result    