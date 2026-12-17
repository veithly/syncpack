# syncpack

Pick a maximum set of equal-width strings that can be used as synchronization
words. A proper nonempty suffix may never equal a prefix of the same length,
even on the same word. Distinct chosen words must also have the requested
minimum Hamming distance. Python 3.10+, no dependencies.

```python
>>> from syncpack import maximum, valid
>>> valid(["abc", "bcd"])
False
>>> vocabulary = ["a00z", "a01z", "a10z", "a11z", "zzzz"]
>>> chosen = maximum(vocabulary, distance=2)
>>> len(chosen), valid(chosen, distance=2)
(2, True)

```

Inputs are iterables of nonempty strings, with each Unicode code point
treated as a symbol. Empty vocabularies are valid. The solver deduplicates
its input; the verifier rejects duplicate entries. Distance is a nonnegative
integer, default 1. Return value: one deterministic sorted tuple, not all ties.

The solver filters self-overlaps and builds the compatibility graph.
A feasible selection is exactly a clique. Recursive search includes or
excludes each vertex. At every node a greedy coloring of the remaining
induced graph bounds how many more vertices a clique can contain. Vertices
are removed in reverse color order, so the same coloring bounds every
remaining prefix. No approximation or random cutoff is used.

This is for small vocabularies: pairwise string checks can take quadratic
time in the word width, graph storage is quadratic in vocabulary size in
bits, and search time can be exponential. A very large code may also reach
Python's recursion limit.

Run `python -B -m unittest -v` and `python -B -m doctest README.md`.
The tests compare the optimizer against exhaustive subset enumeration in
300 seeded cases. MIT license.
