"""LZ78 dictionary-based compression, built from scratch."""

from .lz78 import compress, decompress

__version__ = "0.1.0"

__all__ = ["compress", "decompress"]
