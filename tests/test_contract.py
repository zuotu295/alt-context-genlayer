import importlib.util
import json
from pathlib import Path
import sys
from types import ModuleType, SimpleNamespace
import unittest


class ContractError(Exception):
    pass


class Returned:
    def __init__(self, value):
        self.calldata = value


class VM:
    UserError = ContractError
    Return = Returned

    @staticmethod
    def run_nondet_unsafe(observe, validate):
        result = observe()
        if not validate(Returned(result)):
            raise ContractError("CONSENSUS_DISAGREEMENT")
        return result


def load(name):
    stub = ModuleType("genlayer")
    stub.gl = SimpleNamespace(
        Contract=object, vm=VM, message=SimpleNamespace(sender_address="editor"),
        public=SimpleNamespace(write=lambda fn: fn, view=lambda fn: fn),
        nondet=SimpleNamespace(),
    )
    stub.Address = str
    stub.TreeMap = dict
    path = Path(__file__).resolve().parents[1] / "contracts" / (name + ".py")
    spec = importlib.util.spec_from_file_location(name, path)
    contract = importlib.util.module_from_spec(spec)
    original = sys.modules.get("genlayer")
    sys.modules["genlayer"] = stub
    try:
        spec.loader.exec_module(contract)
    finally:
        if original is None:
            del sys.modules["genlayer"]
        else:
            sys.modules["genlayer"] = original
    return contract


class AltContextTest(unittest.TestCase):
    def setUp(self):
        self.module = load("alt_context")
        self.gl = self.module.gl
        self.contract = self.module.AltContext("publisher")

    def row(self):
        return json.loads(self.contract.get_slot("slot"))

    def mock(self, *answers):
        iterator = iter(answers)
        self.gl.nondet.exec_prompt = lambda *_a, **_k: next(iterator)

    def test_blocked_revision_preserves_active_revision(self):
        c = self.contract
        c.define("slot", "functional", '["Open the form"]')
        c.propose("slot", "Application", "Open the form")
        good = {"purpose": True, "missing": []}
        self.mock(good, good)
        c.assess("slot", 1)
        with self.assertRaisesRegex(ContractError, "PUBLISHER_REQUIRED"):
            c.publish("slot", 1)
        self.gl.message.sender_address = "publisher"
        c.publish("slot", 1)
        with self.assertRaisesRegex(ContractError, "REVISION_NOT_CLEARED"):
            c.publish("slot", 1)
        self.gl.message.sender_address = "editor"
        c.propose("slot", "Application", "Blue icon")
        negative = {"purpose": False, "missing": [0]}
        self.mock(negative, negative)
        c.assess("slot", 2)
        self.assertEqual(self.row()["active"], 1)
        self.assertEqual(self.row()["revisions"][1]["state"], "BLOCKED")

    def test_disagreement_keeps_proposal_pending(self):
        c = self.contract
        c.define("slot", "informative", '["There are two branches"]')
        c.propose("slot", "The diagram has two branches.", "")
        self.mock({"purpose": True, "missing": []}, {"purpose": True, "missing": [0]})
        before = self.row()
        with self.assertRaisesRegex(ContractError, "CONSENSUS_DISAGREEMENT"):
            c.assess("slot", 1)
        self.assertEqual(self.row(), before)

    def test_decorative_requires_empty_alternative(self):
        c = self.contract
        c.define("slot", "decorative", "[]")
        c.propose("slot", "", "Divider")
        c.assess("slot", 1)
        self.assertEqual(self.row()["revisions"][0]["state"], "BLOCKED")
        c.propose("slot", "", "")
        c.assess("slot", 2)
        self.assertEqual(self.row()["revisions"][1]["state"], "CLEARED")
