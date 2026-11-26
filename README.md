# RingPreimageIndex

RingPreimageIndex counts the labelled binary rings that produce a given output in one synchronous update. It returns the exact number and the lexicographically smallest starting ring when one exists.

`index_rule(coordinate, commitment)` accepts a full GitHub commit path and the exact SHA-256 of a JSON rule document. The leader and validators independently fetch the full text, check its digest, and use an LLM to extract a bounded Boolean expression. Each evaluates the expression over all eight neighborhoods. Agreement compares every output bit and the complete evidence. Equivalent expressions produce the same canonical table. Ambiguous rules can be recorded as unknown.

`get_rule(commitment)` returns the full source and normalized table. `preimages(commitment, target)` accepts a binary string of length 3 through 64. Each cell sees the preceding and following cells with wraparound. The solver counts closed walks over the four adjacent-bit pairs. It preserves the smallest prefix reaching each pair and counts all prefixes exactly. Counts are decimal strings, including zero when no predecessor exists. An unknown rule yields null.

The fixtures give different answers for target `1010`. Switching on when the neighbors differ yields four predecessors, including `0001`. Switching on when any of the three bits was one yields zero predecessors.

Install `requirements-dev.txt`, then run `python -m pytest tests -q` and `genvm-lint check contracts/RingPreimageIndex.py`.

[Submission](SUBMISSION.md) · [StudioNet proofs](LIVE_PROOFS.md)
