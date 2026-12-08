class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = set('aeiouAEIOU')
        v = [c for c in s if c in vowels]
        v.reverse()
        r = []
        j = 0
        for i in s:
            if i in vowels:
                r.append(v[j])
                j += 1
            else:
                r.append(i)
            
        return "".join(r)
                
    
        

            
        