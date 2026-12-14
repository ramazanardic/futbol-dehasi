import unittest
import hashlib
import ml_count_forward_preflight as m

class PairTest(unittest.TestCase):
    def setUp(self):
        self.identity = {"fixture":"E0:fixture", "family":"cards", "input_sha":"a"*64, "settlement_sha":"b"*64}
        self.keys = ("Kart 3.5 Üst", "Kart 3.5 Alt")
        self.candidate = {"identity":self.identity.copy(), "probabilities":dict(zip(self.keys, (.4, .6)))}
        self.replay = {"identity":self.identity.copy(), "probabilities":dict(zip(self.keys, (.2, .8)))}
        self.independent = {"identity":self.identity.copy(), "probabilities":dict(zip(self.keys, (.2, .8)))}

    def verify(self):
        return m.verify_option_pair(self.candidate, self.replay, self.independent,
                                    expected_identity=self.identity, catalog=self.keys)

    def test_diff_candidate_passes_but_reference_diff_fails(self):
        pair = self.verify()
        self.assertNotEqual(pair["candidate"], pair["reference"])
        self.independent["probabilities"].update(zip(self.keys, (.3, .7)))
        with self.assertRaisesRegex(ValueError, "Reference"):
            self.verify()

    def test_reject_input_settlement_catalog_and_bad_probability(self):
        for key in ("input_sha", "settlement_sha"):
            with self.subTest(key=key):
                self.candidate["identity"][key] = "c"*64
                with self.assertRaisesRegex(ValueError, "identity"):
                    self.verify()
                self.candidate["identity"][key] = self.identity[key]
        self.candidate["probabilities"]["Kırmızı Kart Var"] = 0.1
        with self.assertRaisesRegex(ValueError, "catalog"):
            self.verify()
        del self.candidate["probabilities"]["Kırmızı Kart Var"]
        self.candidate["probabilities"][self.keys[0]] = float("nan")
        with self.assertRaisesRegex(ValueError, "probability"):
            self.verify()

    def test_canonical_roundtrip_rejects_mutations_and_duplicate_keys(self):
        pair = self.verify()
        wire, digest = m.pack_pair(pair)
        self.assertEqual(m.read_pair(wire, digest), pair)
        with self.assertRaisesRegex(ValueError, "digest"):
            m.read_pair(wire + b" ", digest)
        duplicate = b'{"x":1,"x":2}'
        with self.assertRaisesRegex(ValueError, "canonical"):
            m.read_pair(duplicate, hashlib.sha256(duplicate).hexdigest())
