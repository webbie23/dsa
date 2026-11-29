from typing import List

def vowelStrings(words: List[str], queries: List[List[int]]) -> List[int]:
    vowel = "aeiou"

       
    
    answers = []
    for item  in words:
        s =0
        prefix_sum= [0]
        for l in item:
            if l in vowel:
                s += 1
            prefix_sum.append(s)
        print (prefix_sum)
        for q in queries:
            if answers.append(prefix_sum[q[0]] - prefix_sum[q[1]])


    
                    
            





if __name__ == "__main__":
    words = ["aba","bcb","ece","aa","e"]
    queries = [[0,2],[1,4],[1,1]]
    vowelStrings(words, queries)