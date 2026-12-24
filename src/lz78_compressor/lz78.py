"""LZ78 compression - built from scratch - replaces repeated
substrings with references into a dictionary that both the
compressor and decompressor build identically as they go, needing
no dictionary to be shipped alongside the compressed output.

## Building the dictionary as you scan

The compressor keeps a running match `w` (initially empty) and
scans the input one character at a time. As long as `w + c` is
already a known dictionary phrase, it extends `w` by absorbing `c`.
The moment `w + c` is *not* yet known, it emits `(index of w, c)` -
the longest known prefix plus the one new character that broke it -
then adds `w + c` to the dictionary as a new phrase and resets `w`
to empty. Every emitted token therefore both encodes some input
and grows the dictionary by exactly one new phrase, which is why
the decompressor can rebuild the same dictionary without ever
receiving it directly.

## Why the decompressor doesn't need the dictionary sent to it

Each token `(index, char)` means "whatever phrase was dictionary
entry `index`, followed by `char`." The decompressor starts with
only entry 0 as the empty string, and for every token looks up
`index`'s already-reconstructed phrase, appends `char`, outputs the
result, and adds it as a new dictionary entry itself - exactly
mirroring what the compressor did. Since both sides build the
dictionary from the same stream of tokens in the same order, they
always agree on what each index means, without the dictionary ever
needing to be transmitted.
"""

from __future__ import annotations

__all__ = ["compress", "decompress"]


def compress(text: str):
    """Returns a list of `(index, char)` tuples. `index` is 0 for a
    token whose phrase is a single character not yet seen; `char`
    is `""` only for a final token that exactly matches an existing
    phrase with no trailing new character."""
    dictionary = {"": 0}
    tokens = []
    current = ""

    for char in text:
        candidate = current + char
        if candidate in dictionary:
            current = candidate
        else:
            tokens.append((dictionary[current], char))
            dictionary[candidate] = len(dictionary)
            current = ""

    if current:
        tokens.append((dictionary[current], ""))

    return tokens


def decompress(tokens) -> str:
    phrases = {0: ""}
    output_parts = []

    for index, char in tokens:
        phrase = phrases[index] + char
        output_parts.append(phrase)
        phrases[len(phrases)] = phrase

    return "".join(output_parts)
