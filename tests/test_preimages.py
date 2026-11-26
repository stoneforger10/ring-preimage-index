import hashlib
import json
import re
import sys
from collections import defaultdict
from itertools import product
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
PREFIX = "stoneforger10/ring-preimage-index/" + "a" * 40 + "/fixtures/"
DIFFER = [0, 1, 0, 1, 1, 0, 1, 0]
ANY = [0, 1, 1, 1, 1, 1, 1, 1]
XOR_EXPRESSION = ["XOR", "LEFT", "RIGHT"]
OR_EXPRESSION = ["OR", "LEFT", ["OR", "CENTER", "RIGHT"]]


@pytest.fixture
def index(direct_deploy):
    instance = direct_deploy(str(ROOT / "contracts/RingPreimageIndex.py"))
    return instance, sys.modules[type(instance._instance).__module__]


def mock(vm, name, expression, tampered=False):
    body = (ROOT / "fixtures" / (name + ".json")).read_bytes()
    path = PREFIX + name + ".json"
    vm.clear_mocks()
    vm.mock_web(re.escape("https://raw.githubusercontent.com/" + path) + "$", {
        "method": "GET", "response": {"status": 200, "headers": {}, "body": body + (b" " if tampered else b"")},
    })
    vm.mock_llm(r".*RING PREIMAGE RULE EXTRACTION.*", json.dumps({"expression": expression}))
    return path, hashlib.sha256(body).hexdigest()


@pytest.mark.parametrize(("name", "expression", "table", "count", "witness"), [
    ("neighbors-disagree", XOR_EXPRESSION, DIFFER, "4", "0001"),
    ("any-bit", OR_EXPRESSION, ANY, "0", None),
])
def test_agreed_manual_controls_inversion(index, direct_vm, name, expression, table, count, witness):
    contract, _ = index
    args = mock(direct_vm, name, expression)
    key = contract.index_rule(*args)
    assert key == args[1]
    assert direct_vm.run_validator()
    assert contract.get_rule(key)["table"] == table
    assert contract.preimages(key, "1010") == {"status": "READY", "count": count, "witness": witness}


def test_validator_rejects_changed_rule_and_bytes(index, direct_vm):
    contract, _ = index
    args = mock(direct_vm, "neighbors-disagree", XOR_EXPRESSION)
    contract.index_rule(*args)
    mock(direct_vm, "neighbors-disagree", ["XOR", "RIGHT", "LEFT"])
    assert direct_vm.run_validator()
    mock(direct_vm, "neighbors-disagree", OR_EXPRESSION)
    assert not direct_vm.run_validator()
    mock(direct_vm, "neighbors-disagree", XOR_EXPRESSION, tampered=True)
    assert not direct_vm.run_validator()
    assert contract.index_rule(*args) == args[1]


def test_unknown_rule_and_invalid_target(index, direct_vm):
    contract, _ = index
    key = contract.index_rule(*mock(direct_vm, "neighbors-disagree", None))
    assert direct_vm.run_validator()
    assert contract.preimages(key, "1010") == {"status": "UNKNOWN", "count": None, "witness": None}
    with direct_vm.expect_revert("Expected a binary ring of length 3 through 64"):
        contract.preimages(key, "01")


def test_every_rule_against_direct_ring_enumeration(index):
    _, module = index
    for table in product((0, 1), repeat=8):
        for size in (3, 4):
            rings = ["".join(bits) for bits in product("01", repeat=size)]
            preimages = defaultdict(list)
            for ring in rings:
                output = "".join(str(table[int(ring[pos - 1] + bit + ring[(pos + 1) % size], 2)])
                                 for pos, bit in enumerate(ring))
                preimages[output].append(ring)
            for target in rings:
                expected = preimages[target]
                assert module.invert(table, target) == {
                    "status": "READY", "count": str(len(expected)), "witness": next(iter(expected), None),
                }


def test_sixty_four_cell_counter_is_exact(index):
    _, module = index
    assert module.invert([0] * 8, "0" * 64) == {
        "status": "READY", "count": str(2**64), "witness": "0" * 64,
    }


def test_boolean_normalization_is_bounded(index):
    _, module = index
    assert module.truth_mask(["AND", "LEFT", ["NOT", "RIGHT"]]) == 0x50
    with pytest.raises(ValueError):
        module.truth_mask(["OR", "LEFT"])
    expression = "ONE"
    for _ in range(7):
        expression = ["NOT", expression]
    with pytest.raises(ValueError):
        module.truth_mask(expression)
