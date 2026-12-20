"""Unit tests for Atlas3DSS/monkey-digest-radiocarbon offline verifier."""

from __future__ import annotations

import json
import unittest
from pathlib import Path

import verify_digest

REPO_ROOT = Path(__file__).resolve().parent.parent


class TestVerifyDigest(unittest.TestCase):
    """Verify digest manifest, layer coverage, and offline verifier."""

    def test_verify_repository_passes_cleanly(self) -> None:
        """Confirm full offline verifier passes with zero errors."""
        errors, summary = verify_digest.verify_repository(REPO_ROOT)
        self.assertEqual(errors, [])
        self.assertEqual(summary["status"], "OK")
        self.assertFalse(summary["certifies_zero_unknowns"])
        self.assertEqual(summary["layers"], 6)
        self.assertEqual(summary["hygiene_leaks"], 0)

    def test_digest_manifest_pins_intcal20_and_pvft(self) -> None:
        """Confirm digest.json cross-pins upstream IntCal20 and PVFT hashes."""
        manifest = json.loads(
            (REPO_ROOT / "digest.json").read_text(encoding="utf-8")
        )
        self.assertFalse(manifest["certifies_zero_unknowns"])
        self.assertTrue(manifest["author_not_auditor"])
        self.assertTrue(manifest["no_claude_axiom0_block"])
        self.assertEqual(len(manifest["layers"]), 6)
        upstream = manifest["upstream_pvft_pins"]
        self.assertEqual(
            upstream["intcal20_sha256"],
            "974a66649f2ac8a53e6c99e256b019ac6982f999b12dcf7193162d4c1c09168e",
        )
        self.assertEqual(
            upstream["prereg_01_sha256"],
            "1bed83c5a4f811e8ac390bde109d9759988eb39cfe1e1647ec8818a74645f3c1",
        )
        self.assertEqual(
            upstream["results_01_sha256"],
            "ed04e35c041f6a90d6f25d9057c046d478bb64ac15eb849c5295e8f886840417",
        )

    def test_strip_axiom0_block(self) -> None:
        """Verify Axiom-0 excision strips only the enclosed notice block."""
        sample = (
            "header\n"
            "<!-- ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->\n"
            "Notice \u2014 excluded\n"
            "<!-- /ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->\n"
            "body\n"
        )
        stripped = verify_digest.strip_axiom0_block(sample)
        self.assertNotIn("\u2014", stripped)
        self.assertIn("header", stripped)
        self.assertIn("body", stripped)

    def test_cli_main_exit_zero(self) -> None:
        """Ensure verify_digest.main() returns exit code 0."""
        self.assertEqual(verify_digest.main(), 0)


if __name__ == "__main__":
    unittest.main()
