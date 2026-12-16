class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parts = defaultdict(list)


        for i in range(len(edges)):
            for j in range(i, len(edges)):
                if edges[i][1] == edges[j][0]:
                    parts[j].append(edges[i], edges[j])

        return len(parts)
        