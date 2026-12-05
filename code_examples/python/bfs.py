class Vertex:

    def __init__(self, letter):
        self.letter = letter
        self.color = 'white'
        self.distance = 0
        self.predecessor = None

letters = ['r', 's', 't', 'u', 'v', 'w', 'x', 'y']

V = [Vertex('r'),
      Vertex('s'), Vertex('t'), Vertex('u'), Vertex('v') , Vertex('w'), Vertex('x'), Vertex('y')]
adj_list = [
    [0, 1, 0, 0, 1, 0, 0, 0], # r
    [1, 0, 0, 0, 0, 1, 0, 0], # s
    [0, 0, 0, 1, 0, 1, 0, 0], # t
    [0, 0, 1, 0, 0, 0, 1, 1], # u
    [1, 0, 0, 0, 0, 0, 0, 0], # v
    [0, 1, 1, 0, 0, 0, 1, 0], # w
    [0, 0, 0, 1, 0, 1, 0, 1], # x
    [0, 0, 0, 1, 0, 0, 1, 0], # y
]

def print_vertices(l):
    for v in l:
        print(v.letter, end=', ')
    print()

def bfs(V, adj_list, s):
    for v in V:
        if v == s:
            continue
        v.color = 'white'
        v.distance = 0
        v.predecessor = None

    s.color = 'gray'
    s.d = 0
    s.predecessor = None

    Q = []
    # enqueing s into Q
    Q.append(s)

    count = 0

    while Q:
        print_vertices(Q)

        u = Q.pop(0)
        idx = letters.index(u.letter)

        for pos, v in enumerate(adj_list[idx]):
            if v == 0:
                continue

            if V[pos].color == 'white':
                V[pos].color = 'gray'
                V[pos].distance = u.distance + 1
                V[pos].predecessor = u
                Q.append(V[pos])

        u.color = 'black'

bfs(V, adj_list, V[1])

for v in V:
    print(f'{v.letter} has a distance of {v.distance}, with color of {v.color} and predecessor of {v.predecessor.letter if v.predecessor else None}')
