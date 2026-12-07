from lib.counter import Counter

def parse_input(raw: str):
    return [line.strip() for line in raw.splitlines() if line.strip()]

def part1(data: list[str]) -> int:
    multiples = Counter()
    letters = Counter()

    for id in data:
        seen = set()
        letters.count(id)

        for key, val in letters.items.items():
            if val > 1 and val not in seen:
                seen.add(val)
                multiples.add_char(str(val))

    result = 1
    for _, val in multiples.items.items():
        result *= val

    return result

def LevenshteinDistance(word1: str, word2: str) -> int | None:
    word_len = len(word1)
    if word_len != len(word2):
        return None
    
    costs = [[0 for _ in range(word_len)] for _ in range(word_len)]

    for i in range(word_len): costs[i][0] = i
    for j in range(word_len): costs[0][j] = j

    for i in range(1, word_len):
        for j in range(1, word_len):
            cost = 0 if word1[i - 1] == word2[j - 1] else 1

            costs[i][j] = min(
                costs[i - 1][j] + 1,       # deletion
                costs[i][j - 1] + 1,       # insertion
                costs[i - 1][j - 1] + cost # substitution or match
            )

    return costs[word_len - 1][word_len - 1]

def part2(data: list[str]) -> str:
    # Levenshtein distance
    word_len = len(data)
    for i in range(word_len - 1):
        for j in range(i + 1, word_len):
            if i == j: continue
            if LevenshteinDistance(data[i], data[j]) == 1: # 1 letter difference
                # remove the missmatched letter
                return "".join(c1 for c1, c2 in zip(data[i], data[j]) if c1 == c2)

    return ""