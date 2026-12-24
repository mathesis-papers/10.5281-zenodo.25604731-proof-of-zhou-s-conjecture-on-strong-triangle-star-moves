"""Check the five-move witness for a minimum-degree-five seed."""

from itertools import combinations


def edge(left, right):
    return tuple(sorted((left, right)))


def neighbors(edges, vertex):
    return {other for pair in edges if vertex in pair for other in pair if other != vertex}


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def main():
    vertices = set(range(7))
    edges = set(combinations(sorted(vertices), 2)) - {(0, 6), (1, 4)}
    degree = min(len(neighbors(edges, vertex)) for vertex in vertices)
    require(degree == 5 and len(edges) == 19, 'incorrect seed')
    print(f'Seed: minimum degree {degree}, {len(edges)} edges.')
    history = [
        ('forward', (0, 1, 2), 7, {(0, 1), (0, 2), (1, 2)}, 19),
        ('forward', (0, 3, 4), 8, {(0, 3), (0, 4), (3, 4)}, 19),
        ('reverse', (5, 7, 8), 0, set(), 19),
        ('forward', (1, 5, 7), 9, {(1, 5), (1, 7), (5, 7)}, 19),
        ('reverse', (3, 6, 9), 1, {(3, 6)}, 18),
    ]
    for step, (move, triple, center, expected_pairs, count) in enumerate(history, start=1):
        require(set(triple) <= vertices and len(set(triple)) == 3, f'step {step}: invalid triple')
        pairs = {edge(*pair) for pair in combinations(triple, 2)}
        present = edges & pairs
        require(present == expected_pairs, f'step {step}: present pairs')
        spokes = {edge(center, vertex) for vertex in triple}
        if move == 'forward':
            require(center not in vertices and present == pairs, f'step {step}: forward legality')
            vertices.add(center)
            edges = (edges - pairs) | spokes
            strength = 'forward'
        else:
            require(center in vertices and neighbors(edges, center) == set(triple),
                    f'step {step}: reverse legality')
            vertices.remove(center)
            edges = (edges - spokes) | pairs
            strength = 'strong reverse' if not present else 'non-strong reverse'
        require(all(left < right and {left, right} <= vertices for left, right in edges),
                f'step {step}: invalid edge set')
        require(len(edges) == count, f'step {step}: incorrect edge count')
        labels = ', '.join(f'{left}{right}' for left, right in sorted(present)) or 'none'
        print(f'{step}: {strength}; present pairs {labels}; {len(edges)} edges.')
    print('The seed and endpoint have different edge counts.')


if __name__ == '__main__':
    main()
