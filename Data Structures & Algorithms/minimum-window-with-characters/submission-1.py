class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "":
            return ""
        
        countT = {}
        window = {}

        #add elements in t to map
        for c in t:
            countT[c] = 1 + countT.get(c,0)
        
        have = 0
        need = len(countT)
        result = [-1,-1]
        resultLength = float("infinity")

        left = 0
        for right in range(len(s)):
            current_char = s[right]
            window[current_char] = 1 + window.get(current_char, 0)

            #if current char in T and count matches then update 'have' counter
            if current_char in countT and window[current_char] == countT[current_char]:
                have += 1
            
            while have == need:
                #update our result
                if (right - left + 1) < resultLength:
                    result = [left,right]
                    resultLength = right - left + 1
                #pop from left of our window
                window[s[left]] -= 1
                if s[left] in countT and window[s[left]] < countT[s[left]]:
                    have -=1
                
                left+=1
        left, right = result
        return s[left : right + 1] if resultLength != float("infinity") else ""
            

                



        