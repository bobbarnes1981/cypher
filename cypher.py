
PREDEFINED_ENCODING = 4
encoding = {
    -4: '.',
    -3: ',',
    -2: '\r\n',
    -1: ' ',

    11: 'H',
    12: 'A',
    13: 'R',
    14: 'D', # possibly?
    15: 'E',

    21: 'S',
    22: 'T',
    23: 'B',
    24: 'C',
    25: 'F',

    31: 'G',
    32: 'I',
    33: 'K',
    34: 'L',
    35: 'M',

    41: 'N',
    42: 'O',
    43: 'P',
    44: 'Q',
    45: 'U',

    51: 'V',
    52: 'W',
    53: 'X',
    54: 'Y',
    55: 'Z',

}

cypher_text = [
    23, 45, 24, 33, 32, 41, 31, 11, 12, 35, -2,
    43, 12, 34, 12, 24, 15, -3, -1, 22, 11, 15, -1, 11, 42, 35, 15, -2,
    42, 25, -1, 21, 32, 53, -1, 35, 42, 41, 12, 13, 24, 11, 21, -2,
    25, 13, 42, 35, -1, 44, 45, 15, 15, 41, -2,
    51, 32, 24, 22, 42, 13, 32, 12, -1, 22, 42, -2,
    44, 45, 15, 15, 41, -1, 15, 34, 32, 55, 12, 23, 15, 22, 11, -2,
    22, 11, 15, -1, 24, 32, 22, 54, -1, 42, 25, -2,
    52, 15, 21, 22, 35, 32, 41, 21, 22, 15, 13, -3, -1, 32, 41, -2,
    34, 42, 41, -4
]

def count_unique(cypher_text) -> int:
    return len(set(cypher_text))

def most_common(cypher_text) -> int:
    from collections import Counter
    counter = Counter(cypher_text)
    return counter.most_common(1)[0][0]

def decode(cypher_text) -> list:
    return [encoding[x] if x in encoding else x for x in cypher_text]

def encode(plain_text) -> list:
    reverse_encoding = {v: k for k, v in encoding.items()}
    return [reverse_encoding[x] if x in reverse_encoding else x for x in plain_text]

if __name__ == '__main__':
    print("Unique identifiers:", count_unique(cypher_text)-PREDEFINED_ENCODING)
    print("Most common identifier:", most_common(cypher_text))
    plain_text = decode(cypher_text)
    for x in plain_text:
        print(f" {x}", end='')
    text = encode(['D','O', 'N'])
    for x in text:
        print(f" {x}", end='')