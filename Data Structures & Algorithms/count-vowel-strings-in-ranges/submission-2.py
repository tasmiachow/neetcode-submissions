class Solution:
    def vowelStrings(self, words: List[str], queries: List[List[int]]) -> List[int]:
        vowels = ['a','e','i','o','u']
        prefix = []
        total = 0 
        query = []
        for word in words:
            if word[0] in vowels and word[-1] in vowels:
                total+=1
            prefix.append(total)
            
        # print(prefix)
        for l, r in queries:
            preRight = prefix[r]
            preLeft = prefix[l-1] if l>0 else 0 
            query.append(preRight-preLeft)
        return query