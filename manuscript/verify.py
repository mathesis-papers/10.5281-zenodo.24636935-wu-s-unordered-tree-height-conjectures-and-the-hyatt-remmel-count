from argparse import ArgumentParser
from functools import lru_cache
from math import comb
from pathlib import Path


@lru_cache(None)
def forests(vertices):
    if vertices == 0:
        return ((),)
    return tuple(
        (children,) + suffix
        for first_size in range(1, vertices + 1)
        for children in forests(first_size - 1)
        for suffix in forests(vertices - first_size)
    )


def dimensions(tree):
    if not tree:
        return 1, 0
    children = [dimensions(child) for child in tree]
    return 1 + max(height for height, _ in children), 1 + sum(internal for _, internal in children)


@lru_cache(None)
def unordered(tree):
    return tuple(sorted(unordered(child) for child in tree))


def gap_count(vertices):
    return sum(
        (2 * index + 1) * comb(vertices + index - 1, 2 * index + 4)
        for index in range(vertices - 4)
    )


def multiply(left, right):
    return [sum(left[i] * right[k - i] for i in range(len(left)) if 0 <= k - i < len(right))
            for k in range(len(left) + len(right) - 1)]


def check(condition, description):
    if not condition:
        raise ValueError(description)


def read_table(path):
    data = [line.split() for line in path.read_text().splitlines()
            if line.strip() and not line.startswith('#')]
    table = [(int(index), int(value)) for index, value in data]
    check([index for index, _ in table] == list(range(1, 201)), 'Table indices')
    return table


def coefficients(denominator):
    numerator = [0, 0, 0, 0, 0, 1, -1, 1]
    expansion = []
    for index in range(201):
        rhs = numerator[index] if index < len(numerator) else 0
        expansion.append(rhs - sum(denominator[lag] * expansion[index - lag]
                                   for lag in range(1, min(index + 1, len(denominator)))))
    return expansion


def main():
    parser = ArgumentParser(description='Check the rooted-tree counts against the two OEIS tables.')
    parser.add_argument('ordered_table', type=Path, help='Andrew Howroyd’s OEIS A358588 table')
    parser.add_argument('unordered_table', type=Path, help='Andrew Howroyd’s OEIS A358587 table')
    args = parser.parse_args()

    pair = multiply([1, -1], [1, -1])
    ordered_den = multiply(multiply(pair, [1, -1]), multiply([1, -3, 1], [1, -3, 1]))
    unordered_den = multiply(multiply(pair, [1, 1]), multiply([1, -2], [1, -2]))
    check(ordered_den == [1, -9, 32, -58, 58, -32, 9, -1], 'A358588 denominator coefficients')
    check(unordered_den == [1, -5, 7, 1, -8, 4], 'A358587 denominator coefficients')
    ordered_gf = coefficients(ordered_den)
    unordered_gf = coefficients(unordered_den)
    check(ordered_gf[:8] == [0, 0, 0, 0, 0, 1, 8, 41], 'A358588 initial values')
    check(unordered_gf[:8] == [0, 0, 0, 0, 0, 1, 4, 14], 'A358587 initial values')

    for vertices in range(1, 12):
        trees = forests(vertices - 1)
        check(len(trees) == len(set(trees)) == comb(2 * (vertices - 1), vertices - 1) // vertices,
              f'Plane tree enumeration at n={vertices}')
        hits = [tree for tree in trees if (dims := dimensions(tree))[0] == dims[1]]
        check(len(hits) == gap_count(vertices) == ordered_gf[vertices], f'A358588 count at n={vertices}')
        check(len({unordered(tree) for tree in hits}) == unordered_gf[vertices], f'A358587 count at n={vertices}')

    for index, value in read_table(args.ordered_table):
        check(ordered_gf[index] == gap_count(index) == value, f'A358588 coefficient, sum and table at n={index}')
    for index, value in read_table(args.unordered_table):
        check(unordered_gf[index] == value, f'A358587 coefficient and table at n={index}')
    print('Direct ordered enumeration and its unordered classes agree with both formulas for 1 <= n <= 11.')
    print('Both rational series and signed recurrences agree with the OEIS tables for 1 <= n <= 200.')
    print('The ordered binomial formula agrees with A358588 for 1 <= n <= 200.')


if __name__ == '__main__':
    main()
