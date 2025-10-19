
####A1
def matr(n,file = "graf.in", orientat = False):
    mat = [[0]*(n+1) for _ in range(n+1)]
    with open(file,"r") as f:
        linii= f.readlines()[1:]
        for line in linii:
            x,y = map(int, line.split())
            if orientat == False:
                mat[x][y] = 1
                mat[y][x] = 1
            else:
                mat[x][y] = 1
    return mat

def afis(mat, n):
    for i in range(1,n+1):
        print(" ".join(map(str,mat[i][1:n+1])))

####A2
    def lista(orientat,file = "graf.in"):
        dict = {}
        with open(file,"r") as f:
            linii = f.readlines()[1:]
            for line in linii:
                x,y = map(int,line.split())
                if orientat == True:
                    if x not in dict:
                        dict[x] = [y]
                    else:
                        dict[x].append(y)
                else:
                    if x not in dict:
                        dict[x] = [y]
                    else:
                        dict[x].append(y)
                    if y not in dict:
                        dict[y] = [x]
                    else:
                        dict[y].append(x)

        return dict



####A3

def matr_to_list(mat):
    lista = {}

    for n in range (1,len(mat)):
        for i in range (1,len(mat[n])):
            if mat[n][i] == 1:
                if n not in lista:
                    lista[n] = [i]
                else:
                    lista[n].append(i)
    return lista

def list_to_matr(lista):
    mat = [[0] * (n + 1) for _ in range(n + 1)]
    for nod in lista:
        for item in lista[nod]:
            mat[nod][item] = 1

    return mat


####BFS B1 a)
def bfs(n,lista,s):
    dist = [-1] * (n + 1)
    dist[s] = 0
    coada = [s]

    while coada:
        nod = coada[0]
        coada = coada[1:]
        for vecin in lista[nod]:
            if dist[vecin] == -1:
                dist[vecin] = dist[nod] + 1
                coada.append(vecin)

    return dist[1:]


### B)
def bfs_s_la_x(n, lista, s, x):
    dist = [-1] * (n + 1)
    prev = [-1] * (n + 1)
    dist[s] = 0
    coada = [s]

    while coada:
        nod = coada.pop(0)
        if nod == x:
            break
        for vecin in lista[nod]:
            if dist[vecin] == -1:
                dist[vecin] = dist[nod] + 1
                prev[vecin] = nod
                coada.append(vecin)

    if dist[x] == -1:
        return -1, []

    drum = []
    current = x
    while current != -1:
        drum.append(current)
        current = prev[current]
    drum.reverse()

    return drum

###MAIN


orientat = True
with open("graf.in","r") as f:
    n,m,s = map(int,f.readline().split())

mat = matr(n,"graf.in",orientat)
#print(mat)
afis(mat,n)

listaad = lista(orientat,"graf.in")

print(listaad)


listmat = matr_to_list(mat)

matlist = list_to_matr(listaad)
afis(matlist,n)
#print(listmat)
#bfs = bfs(n,listaad,s)
#print(" ".join(map(str,bfs)))


