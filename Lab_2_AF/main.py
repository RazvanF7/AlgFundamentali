###### Problema 1


# from collections import deque
#
# def bipartit(n,muchii):
#     graf = [[] for _ in range (n+1)]
#     for u,v in muchii:
#         graf[u].append(v)
#         graf[v].append(u)
#
#     echipe = [-1]*(n+1)
#
#     for start in range(1,n+1):
#         if echipe[start]==-1:
#             echipe[start] = 0
#             coada = deque([start])
#             while coada:
#                 nod = coada.popleft()
#
#                 for vecin in graf[nod]:
#                     if echipe[vecin] == -1:
#                         echipe[vecin] = 1-echipe[nod]
#                         coada.append(vecin)
#                     elif echipe[vecin] == echipe[nod]:
#                         return "IMPOSSIBLE"
#
#     return [x+1 for x in echipe[1:]]
#
#
# n, m = map(int, input().split())
# muchii = []
#
# for _ in range(m):
#     u, v = map(int, input().split())
#     muchii.append((u, v))
#
# rezultat = bipartit(n, muchii)
# if rezultat == "IMPOSSIBLE":
#     print(rezultat)
# else:
#     print(*rezultat)
#


#######Problema 3


from collections import deque

def cnt_camere(n,m,harta):
    vizitat = [[False]*m for _ in range(n)]
    direc = [(1,0),(-1,0),(0,1),(0,-1)]
    camere = 0

    for i in range(n):
        for j in range(m):
            if harta[i][j] == '.' and not vizitat[i][j]:
                camere+= 1
                q = deque()
                q.append((i,j))
                vizitat[i][j] = True
                while q:
                    x,y = q.popleft()
                    for dx,dy in direc:
                        nx,ny = x+dx,y+dy
                        if 0<= nx < n and 0<= ny < m:
                            if not vizitat[nx][ny] and harta[nx][ny] == ".":
                                vizitat[nx][ny] = True
                                q.append((nx,ny))
    return camere



n,m = map(int,input().split())
harta = []
for i in range(n):
    harta.append(input())

print(harta)

# import sys
# from collections import deque
#
#
# def count_rooms(n, m, grid):
#     visited = [[False] * m for _ in range(n)]
#     dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
#     rooms = 0
#
#     for i in range(n):
#         for j in range(m):
#             if grid[i][j] == '.' and not visited[i][j]:
#                 rooms += 1
#                 q = deque()
#                 q.append((i, j))
#                 visited[i][j] = True
#                 while q:
#                     x, y = q.popleft()
#                     for dx, dy in dirs:
#                         nx, ny = x + dx, y + dy
#                         if 0 <= nx < n and 0 <= ny < m:
#                             if not visited[nx][ny] and grid[nx][ny] == '.':
#                                 visited[nx][ny] = True
#                                 q.append((nx, ny))
#     return rooms
#
#
# def main():
#     data = sys.stdin.read().split()
#     n = int(data[0]);
#     m = int(data[1])
#     grid = data[2:2 + n]
#     print(count_rooms(n, m, grid))
#
#
# if __name__ == "__main__":
#     main()
