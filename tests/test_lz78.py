import random
import string

from lz78_compressor import compress, decompress


class TestRoundTrip:
    def test_round_trips_a_classic_repeating_pattern(self):
        text = "ABABABABABABABABA"
        assert decompress(compress(text)) == text

    def test_round_trips_various_strings(self):
        test_strings = [
            "",
            "a",
            "aaaaaaaaaa",
            "abcabcabcabc",
            "the quick brown fox jumps over the lazy dog",
            "aaaaaaaaaabbbbbbbbbbccccccccc",
            "mississippi",
        ]
        for text in test_strings:
            assert decompress(compress(text)) == text


class TestCompressionEffectiveness:
    def test_highly_repetitive_text_compresses_to_far_fewer_tokens_than_characters(self):
        repetitive = "ab" * 1000
        tokens = compress(repetitive)
        assert len(tokens) < len(repetitive) / 2
        assert decompress(tokens) == repetitive


class TestRandomStressRoundTrip:
    def test_round_trips_many_random_strings_across_alphabets(self):
        """The core correctness property: whatever gets compressed
        must decompress back to exactly the original string -
        across many random lengths and alphabet sizes, since a
        smaller alphabet creates more repeated substrings and
        exercises the dictionary-building logic more heavily."""
        rng = random.Random(0)
        for _trial in range(100):
            length = rng.randint(0, 200)
            alphabet = rng.choice(["ab", "abc", string.ascii_lowercase, "01"])
            text = "".join(rng.choice(alphabet) for _ in range(length))
            assert decompress(compress(text)) == text
