from typing import List

def vowelStrings(words: List[str], queries: List[List[int]]) -> List[int]:
    vowel = "aeiou"
    i = 0
    s = [0]
    answer = []

    for item in (words):
        if item[0] in vowel and item[-1] in vowel:
            i += 1
        s.append(i)

    answer = [for q in queries: # [[0,2],[0,1],[2,2]]
        # 0,1,2,3
        print (s[q[1]],s[q[0]-1] )
        answer.append(s[q[1]+1] - s[q[0]])

    print("s=",s)
    return(answer)



VOWELS = 'aeiou'
class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        prefix_sum = [ 0 ]
        pfx_sum = 0
        for w in words:
            if w[0] in VOWELS and w[-1] in VOWELS:
                pfx_sum += 1
            prefix_sum.append(pfx_sum)

        out = [ prefix_sum[qend+1] - prefix_sum[qstart] for qstart, qend in queries ]
        return out



if __name__ == "__main__":
    #words = ["aba","bcb","ece","aa","e"]
    #queries = [[0,2],[1,4],[1,1]]
    words = ["a","e","i"]
    queries = [[0,2],[0,1],[2,2]]
    print ("answer=",vowelStrings(words, queries))
    
