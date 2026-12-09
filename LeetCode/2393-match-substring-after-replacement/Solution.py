class Solution:
    def matchReplacement(self, s, sub, mappings):
        mp={}
        for old,new in mappings:
            if old not in mp:
                mp[old]=[]
            mp[old].append(new)
        for i in range(len(s)-len(sub)+1):
            count=0
            for j in range(len(sub)):
                if sub[j]==s[i+j]:
                    count+=1
                elif sub[j] in mp and s[i+j] in  mp[sub[j]]:
                    count+=1
                else:
                    break
            if count==len(sub):
                return True
        return False