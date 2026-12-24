# lz78-compressor

LZ78 compression - built entirely from scratch - replaces repeated
substrings with references into a dictionary that both the
compressor and decompressor build identically as they go, needing
no dictionary to be shipped alongside the compressed output.

## Decisions worth knowing

- **Building the dictionary as you scan**: the compressor extends a
  running match `w` as long as `w + c` is already known; the moment
  it isn't, it emits `(index of w, c)` and adds `w + c` as a new
  dictionary phrase. Every emitted token both encodes input and
  grows the dictionary by exactly one phrase.
- **Why the dictionary never needs to be transmitted**: each token
  `(index, char)` means "dictionary entry `index`'s phrase, followed
  by `char`." The decompressor rebuilds the same dictionary from
  entry 0 (empty string) forward, in the same order the compressor
  built it, so both sides always agree on what each index means.

## Usage

```python
from lz78_compressor import compress, decompress

tokens = compress("ABABABABABABABABA")
decompress(tokens) == "ABABABABABABABABA"  # True
```

## Tests

`pytest` (4 tests, including a classic repeating-pattern example)
plus an end-to-end demo: a repetitive log file, a DNA-like
sequence with repeating motifs, and a contrast against a string
with no repetition at all (which compresses poorly, as expected).

- `test_round_trips_many_random_strings_across_alphabets` is the
  strongest available correctness check - across 100 random texts
  with varying lengths and alphabet sizes, decompressing what was
  compressed must always exactly reproduce the original.

## Known limitations

- Tokens are returned as `(index, char)` Python tuples, not packed
  into a byte stream - a production codec would need a binary
  serialization format on top of this to actually shrink file size
  on disk; this project focuses on the dictionary-building
  algorithm itself.
- No repetition means no compression benefit: a string where every
  character is distinct produces roughly one token per character,
  which is the expected (not a flaw) worst case for any
  dictionary-based scheme.
