"""Problem 3: choose the cheapest trails that connect every park site (Kruskal's algorithm).

Usage: python kruskal.py park_resources/park_input1.txt
       python kruskal.py < park_resources/park_input1.txt   (Command Prompt, Git Bash, macOS, Linux)

Input:  line 1 lists the site names. Every later line is one trail: two site
        names and a whole-number cost. A pair may appear more than once, and a
        trail may name the same site twice.
Output: "Trails to pave:", the trails in the order Kruskal's algorithm accepts
        them (each written as in the input), and "Total cost: <sum>";
        or "Cannot connect all sites".
"""
import sys

from shared_io import InputError, read_input, run, to_int

EXAMPLE = "python kruskal.py park_resources/park_input1.txt"


class UnionFind:
    """Disjoint sets of the numbers 0 .. count - 1: here, the groups of sites already connected.

    Each set is a tree: parent[x] is x's parent, and a root is its own parent.
    The root names the set, so two sites are connected exactly when find()
    returns the same root for both.
    """

    def __init__(self, count):
        self.parent = list(range(count))     # every site starts alone, as its own root
        self.size = [1] * count              # size[root]: the number of sites in its set
        self.sets = count

    def find(self, x):
        """Return the root of x's set.

        Path compression: every node passed on the way up is then linked
        straight to the root, so later finds from them take one step.
        """
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while x != root:
            next_up = self.parent[x]
            self.parent[x] = root
            x = next_up
        return root

    def union(self, a, b):
        """Join the sets of a and b. Return False if they are already one set.

        False means a and b are already connected, so a trail between them would
        close a cycle. Union by size: the smaller tree goes under the root of the
        larger one, which keeps every tree O(log n) tall.
        """
        root_a, root_b = self.find(a), self.find(b)
        if root_a == root_b:
            return False
        if self.size[root_a] < self.size[root_b]:
            root_a, root_b = root_b, root_a
        self.parent[root_b] = root_a
        self.size[root_a] += self.size[root_b]
        self.sets -= 1
        return True


def parse(text):
    """Return (sites, trails): trails are (site number, site number, cost, text as written)."""
    lines = [(number, line.split()) for number, line in enumerate(text.splitlines(), start=1)
             if line.strip()]
    if not lines:
        raise InputError("the file is empty; the first line must list the site names")
    sites = lines[0][1]
    number_of = {}
    for name in sites:
        if name in number_of:
            raise InputError(f"line {lines[0][0]}: site {name} is listed more than once")
        number_of[name] = len(number_of)
    trails = []
    for number, words in lines[1:]:
        if len(words) != 3:
            raise InputError(f"line {number}: a trail must be two site names and a cost, "
                             f"but the line is {' '.join(words)!r}")
        for name in words[:2]:
            if name not in number_of:
                raise InputError(f"line {number}: {name} is not one of the sites on line 1")
        cost = to_int(words[2], f"line {number}: the cost")
        trails.append((number_of[words[0]], number_of[words[1]], cost, " ".join(words)))
    return sites, trails


def kruskal(site_count, trails):
    """Return the indexes of the trails to pave, in the order they are accepted,
    or None if the trails cannot connect every site.

    The trails are considered from cheapest to most expensive. sorted() is
    stable, so trails of equal cost keep their input order. A trail is paved
    if it joins two sites that are not connected yet; otherwise it would close
    a cycle and is skipped. The loop stops as soon as every site is connected.
    """
    connected = UnionFind(site_count)
    paved = []
    for k in sorted(range(len(trails)), key=lambda k: trails[k][2]):
        if connected.sets == 1:
            break
        a, b, _, _ = trails[k]
        if connected.union(a, b):
            paved.append(k)
    return paved if connected.sets == 1 else None


def main():
    data = read_input(sys.argv[1:], EXAMPLE)
    sites, trails = parse(data.decode("utf-8", "replace"))
    paved = kruskal(len(sites), trails)
    if paved is None:
        print("Cannot connect all sites")
        return
    print("Trails to pave:")
    for k in paved:
        print(f"  {trails[k][3]}")
    print(f"Total cost: {sum(trails[k][2] for k in paved)}")


if __name__ == "__main__":
    run(main)
