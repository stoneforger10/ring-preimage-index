# StudioNet proofs

[Current deployment](https://explorer-studio.genlayer.com/address/0xe995d5EBAFE18a0376E9F19ba0Cd5B70bB597df9) ·
[Pinned source](https://github.com/stoneforger10/ring-preimage-index/blob/fd4077cc2fb7af49dd7578d0d3e6e45d63969083/contracts/RingPreimageIndex.py) ·
[Machine-readable journal](PROOFS.json)

The [initial rule registration](https://explorer-studio.genlayer.com/tx/0x83fcf178f53bcab2eb34afd5213724c85790438ebd7c42cbde566374c3b6b8bc) finalized with majority disagreement. A direct contract read confirmed the rule was absent. The initial version asked the model to enumerate the truth table. The revised version extracts a bounded Boolean expression and evaluates the eight bits deterministically at each node. [Initial journal](INITIAL_ATTEMPT.json)

The [revised deployment](https://explorer-studio.genlayer.com/tx/0xd9a3c60c59761c52dc4d3de6aac305921f4626cf80b81a6c65be7800ee9b92b6) finalized with majority agreement and recorded validator execution. Deployed source matched the pinned repository source after line-ending normalization.

The [neighbors-differ rule registration](https://explorer-studio.genlayer.com/tx/0xe1318b182b1b01cb3aef4b2e2655138fafd34c60c1147c8602b333ac29420574) finalized with majority agreement. The contract returned four predecessors for target `1010` and witness `0001`. Independent enumeration found `0001`, `0100`, `1011`, and `1110`.

The [any-bit rule registration](https://explorer-studio.genlayer.com/tx/0xdc1b58627b178b8872a8e9f056245909f955112627d13db23fc97c649f31f2c3) finalized with majority agreement. The contract returned zero predecessors for `1010`, which matched independent enumeration. The journal preserves the complete source text, exact truth table, and readback for each rule.

An RPC failure interrupted the second registration before broadcast. The recorded latest and pending nonce checks and rule read confirmed its absence before the proof resumed.

`npm ci` followed by `node scripts/live.mjs --verify-only` rechecks the revised deployment, both rules, and both counts.
