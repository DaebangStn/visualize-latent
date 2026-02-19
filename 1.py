import matplotlib.pyplot as plt


vs = [[1, 1, 1],
    [1, 1, -1],
     [1, -1, 1],
    [1, -1, -1],
    [-1, 1, 1],
    [-1, 1, -1],
    [-1, -1, 1],
    [-1, -1, -1]]

c = [2, 3, 5]
vcs = []

for v in vs:
    vc = [v[0] - c[0], v[1] - c[1], v[2] - c[2]]
    vc = [vc[0]/vc[2], vc[1]/vc[2]]
    vcs.append(vc)

edge_idx = [[0, 1], [0, 2], [0, 4], [1, 3], [1, 5], [2, 3], [2, 6], [3, 7], [4, 5], [4, 6], [5, 7], [6, 7]]

for idx in edge_idx:
    plt.plot([vcs[idx[0]][0], vcs[idx[1]][0]], [vcs[idx[0]][1], vcs[idx[1]][1]], 'k')

plt.show()