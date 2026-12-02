class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        #find the groups
        adj=defaultdict(list)
        for p in pairs:
            a,b =p
            adj[a].append(b)
            adj[b].append(a)
        
        visited=set()
        def dfs(node, path):
            visited.add(node)
            path.append(node)
            for nei in adj[node]:
                if nei not in visited:
                    dfs(nei,path)
            
            return
        ans=[0]*(len(s))
        for i in range(len(s)):
            if i not in visited:
                curr=[]
                dfs(i,curr)
                print(curr)
                ch=[]
                for i in curr:
                    ch.append(s[i])
                ch.sort()
                curr.sort()
                for i in range(len(ch)):
                    ans[curr[i]]=ch[i]
        return ''.join(ans)




