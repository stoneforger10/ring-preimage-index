# RingPreimageIndex — Exact Cellular Automaton Preimages

**Contribution type** Builder → Intelligent Contracts

RingPreimageIndex counts how many labelled binary rings produce a requested output in one synchronous step. It returns the exact count and the smallest predecessor in lexicographic order. The solver tracks four adjacent-bit pairs, with exact counts for rings up to 64 cells.

The leader and validators independently fetch the complete commit-pinned rule, verify its SHA-256, and use an LLM to extract a bounded Boolean expression. Each evaluates it over the eight possible neighborhoods. Agreement compares the full evidence and every table bit exactly. The accepted table determines which predecessors exist.

For target `1010`, the rule that activates a cell when its neighbors differ allows four predecessors. The smallest is `0001`. The rule that activates a cell when any of the three bits was one allows zero predecessors. Both sample descriptions include a superseded procedure that the interpretation must disregard.

GenVM lint and seven local tests passed. The suite checks expression normalization and exact validator agreement. The solver matched direct enumeration in 6,144 cases across all 256 elementary rules and all targets of ring lengths three and four.

The initial table-extraction version reached majority disagreement and left the rule absent. The revised deployment uses Boolean expression normalization. Both rule registrations on the revised version finalized with majority agreement, and the live counts matched independent enumeration.

[GitHub repository](https://github.com/stoneforger10/ring-preimage-index) ·
[StudioNet deployment](https://explorer-studio.genlayer.com/address/0xe995d5EBAFE18a0376E9F19ba0Cd5B70bB597df9) ·
[Verified receipts](https://github.com/stoneforger10/ring-preimage-index/blob/main/LIVE_PROOFS.md)
