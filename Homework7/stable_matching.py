"""Problem 3: stable matching with the Gale-Shapley algorithm, men proposing.

Usage: python stable_matching.py marriage/marraige_ten.txt

Input:  line 1 = n, then n lines for the men and n lines for the women. Each
        line is a name followed by all n names of the opposite sex, most
        preferred first. Blank lines are ignored.
Output: the input, then one "<man> <woman>" line per couple, in the order the
        women appear in the input. An invalid file gets an error message.
"""
import sys


class InputError(Exception):
    """The input file is invalid. The message says what is wrong."""


def read_people(text):
    """Return n and the person lines as (line number, [name, choice, ...]).

    Raises InputError if the first non-blank line is not a positive integer
    or there are not exactly 2n person lines after it.
    """
    lines = [(number, line.split())
             for number, line in enumerate(text.splitlines(), start=1) if line.strip()]
    if not lines:
        raise InputError("the file is empty; the first line must be a positive integer n")
    number, words = lines[0]
    try:
        n = int(words[0]) if len(words) == 1 else 0
    except ValueError:
        n = 0
    if n <= 0:
        raise InputError(f"line {number}: the first line must be a positive integer n, "
                         f"but it is {' '.join(words)!r}")
    people = lines[1:]
    if len(people) != 2 * n:
        raise InputError(f"n = {n}, so there must be {2 * n} person lines ({n} men, then "
                         f"{n} women), but there are {len(people)}")
    return n, people


def check_unique_names(people, role):
    """Raise InputError if a name appears more than once as a person among these men (or women).

    Names are checked within each sex. The supplied files use some names for
    both a man and a woman (Leslie in marriage_hundred.txt), and the supplied
    answers treat those files as valid. That is unambiguous, because a man's
    list only names women and a woman's list only names men.
    """
    first_line = {}
    for number, words in people:
        name = words[0]
        if name in first_line:
            raise InputError(f"line {number}: {name} appears more than once as a person among "
                             f"the {role} (also on line {first_line[name]})")
        first_line[name] = number


def preference_list(person, numbers, role, others):
    """Return a person's choices as numbers, most preferred first.

    numbers maps each name of the opposite sex to its number (its position in
    the file). The choices must be exactly those n names, each listed once;
    otherwise InputError says what is wrong.
    """
    number, words = person
    name, choices = words[0], words[1:]
    if len(choices) != len(numbers):
        count = f"{len(choices)} name" + ("" if len(choices) == 1 else "s")
        raise InputError(f"line {number}: {role} {name} lists {count}, "
                         f"but must list all {len(numbers)} {others}")
    result = []
    listed = set()
    for choice in choices:
        if choice not in numbers:
            raise InputError(f"line {number}: {role} {name} lists {choice}, "
                             f"who is not one of the {others}")
        if choice in listed:
            raise InputError(f"line {number}: {role} {name} lists {choice} more than once")
        listed.add(choice)
        result.append(numbers[choice])
    return result


def parse_input(text):
    """Check the input and return (men, women, men_prefs, women_rank).

    men, women        the names in file order; a person's number is their position.
    men_prefs[m]      man m's list of woman numbers, most preferred first.
    women_rank[w][m]  the position of man m in woman w's list (0 = her first choice),
                      so she can compare two men with a single < comparison.
    """
    n, people = read_people(text)
    check_unique_names(people[:n], "men")
    check_unique_names(people[n:], "women")
    men = [words[0] for _, words in people[:n]]
    women = [words[0] for _, words in people[n:]]
    man_number = {name: m for m, name in enumerate(men)}
    woman_number = {name: w for w, name in enumerate(women)}

    men_prefs = [preference_list(person, woman_number, "man", "women") for person in people[:n]]
    women_rank = []
    for person in people[n:]:
        rank = [0] * n
        for position, m in enumerate(preference_list(person, man_number, "woman", "men")):
            rank[m] = position
        women_rank.append(rank)
    return men, women, men_prefs, women_rank


def stable_matching(men_prefs, women_rank):
    """Run Gale-Shapley with the men proposing. Return partner[w], the man matched to woman w.

    free_men is a stack of the unmatched men. next_choice[m] is how far man m
    has got down his list, so he never proposes to the same woman twice.
    Each proposal moves one man one place down his list, so there are at most
    n * n proposals and the algorithm takes O(n^2) time.
    """
    n = len(men_prefs)
    next_choice = [0] * n
    partner = [None] * n                    # partner[w]: man matched to woman w, or None
    free_men = list(range(n - 1, -1, -1))   # man 0 on top, so men start in file order

    while free_men:
        m = free_men.pop()
        if next_choice[m] == n:             # proposed to every woman (impossible with
            continue                        # complete lists, but stops the loop safely)
        w = men_prefs[m][next_choice[m]]    # the best woman he has not proposed to yet
        next_choice[m] += 1
        current = partner[w]
        if current is None:                 # she is unmatched: she accepts
            partner[w] = m
        elif women_rank[w][m] < women_rank[w][current]:
            partner[w] = m                  # she prefers m: she trades up,
            free_men.append(current)        # and her old partner is unmatched again
        else:
            free_men.append(m)              # she rejects m; he tries his next choice later
    return partner


def main():
    if len(sys.argv) != 2:
        print("Error: give exactly one input file, for example:  "
              "python stable_matching.py marriage/marraige_ten.txt")
        sys.exit(1)
    path = sys.argv[1]
    try:
        with open(path, encoding="utf-8-sig") as f:
            text = f.read()
        men, women, men_prefs, women_rank = parse_input(text)
    except OSError as error:
        print(f"Error: cannot read {path}: {error.strerror}")
        sys.exit(1)
    except InputError as error:
        print(f"Error in {path}: {error}")
        sys.exit(1)

    print(f"Input ({path}):")
    for line in text.splitlines():
        if line.strip():
            print(line.strip())
    print()
    print("Stable matching (men proposing), one couple per line in the order the women appear:")
    partner = stable_matching(men_prefs, women_rank)
    for w, woman in enumerate(women):
        print(f"{men[partner[w]]} {woman}")


if __name__ == "__main__":
    main()
