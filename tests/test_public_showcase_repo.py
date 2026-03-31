import json
import unittest
from pathlib import Path

from scripts import generate_private_audit_inventory


ROOT = Path(__file__).resolve().parents[1]


class PublicShowcaseRepoTests(unittest.TestCase):
    def test_required_public_files_exist(self):
        required = [
            ROOT / "README.md",
            ROOT / "docs" / "PUBLIC_BOUNDARIES.md",
            ROOT / "docs" / "CAPABILITY_MAP.md",
            ROOT / "docs" / "GLOSSARY.md",
            ROOT / "docs" / "SHOWCASE_NOTES.md",
            ROOT / "LICENSE",
            ROOT / "manifests" / "public-module-map.json",
            ROOT / "manifests" / "public-capability-families.json",
            ROOT / "manifests" / "showcase-signal-matrix.json",
            ROOT / "manifests" / "private-audit-inventory.csv",
            ROOT / "apps" / "api-surface" / "contracts.py",
            ROOT / "apps" / "api-surface" / "query_families.py",
            ROOT / "apps" / "operator-surface" / "surface_manifest.json",
            ROOT / "platform" / "vision-runtime" / "interfaces.py",
            ROOT / "platform" / "vision-runtime" / "multi_camera_runtime.py",
            ROOT / "platform" / "vision-runtime" / "correlation_surface.py",
            ROOT / "platform" / "control-plane" / "runtime_topology.py",
            ROOT / "platform" / "control-plane" / "supervision_surface.py",
            ROOT / "platform" / "control-plane" / "edge_fleet_surface.py",
            ROOT / "platform" / "assistant" / "agent_surface.py",
            ROOT / "platform" / "assistant" / "context_families.py",
            ROOT / "platform" / "assistant" / "investigation_flow.py",
            ROOT / "ops" / "access-control" / "policy_surface.py",
            ROOT / "ops" / "access-control" / "audit_surface.py",
            ROOT / "ops" / "access-control" / "review_paths.py",
        ]
        missing = [str(path.relative_to(ROOT)) for path in required if not path.exists()]
        self.assertEqual([], missing, f"Missing required public files: {missing}")

    def test_no_forbidden_paths_exist(self):
        forbidden = [
            ROOT / "apps" / "web" / "src",
            ROOT / "apps" / "fastapi" / "services",
            ROOT / "apps" / "fastapi" / "db" / "migrations",
            ROOT / "docs" / "redesign",
            ROOT / "docs" / "roadmap",
            ROOT / "docs" / "agent",
            ROOT / "docs" / "private",
            ROOT / "legacy",
        ]
        present = [str(path.relative_to(ROOT)) for path in forbidden if path.exists()]
        self.assertEqual([], present, f"Forbidden private-style paths present: {present}")

    def test_readme_states_public_intent(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        phrases = [
            "public showcase",
            "implementation intentionally omitted",
            "multi-camera",
            "llm",
            "rbac",
            "edge",
            "postgresql",
            "control plane",
            "incident",
            "portfolio",
        ]
        missing = [phrase for phrase in phrases if phrase not in readme.lower()]
        self.assertEqual([], missing, f"README is missing public intent phrases: {missing}")

    def test_module_manifest_is_capability_first(self):
        manifest = json.loads((ROOT / "manifests" / "public-module-map.json").read_text(encoding="utf-8"))
        modules = {entry["id"] for entry in manifest["modules"]}
        self.assertIn("api-surface", modules)
        self.assertIn("operator-surface", modules)
        self.assertIn("vision-runtime", modules)
        self.assertIn("control-plane", modules)
        self.assertIn("assistant-surface", modules)
        self.assertIn("access-control", modules)

    def test_signal_matrix_covers_cross_cutting_complexity(self):
        matrix = json.loads((ROOT / "manifests" / "showcase-signal-matrix.json").read_text(encoding="utf-8"))
        capability_ids = {row["capability"] for row in matrix["signals"]}
        self.assertIn("multi-camera-correlation", capability_ids)
        self.assertIn("edge-fleet-operations", capability_ids)
        self.assertIn("assistant-investigation", capability_ids)
        self.assertIn("rbac-review-governance", capability_ids)

    def test_audit_generator_skips_problematic_vendor_paths(self):
        self.assertTrue(
            generate_private_audit_inventory.should_skip_relative_path("legacy/ui-draft/web/node_modules/.bin/acorn")
        )

    def test_audit_inventory_covers_private_repo_and_key_examples(self):
        with (ROOT / "manifests" / "private-audit-inventory.csv").open(encoding="utf-8", newline="") as handle:
            rows = list(generate_private_audit_inventory.csv.DictReader(handle))
        self.assertGreaterEqual(len(rows), 600)
        by_path = {row["private_path"]: row for row in rows}
        self.assertEqual("DROP", by_path["apps/web/src/App.jsx"]["classification"])
        self.assertEqual("ABSTRACT", by_path["apps/fastapi/main.py"]["classification"])
        self.assertEqual("DROP", by_path["docs/private/local-db.md"]["classification"])
        self.assertEqual("CARRY", by_path["LICENSE"]["classification"])


if __name__ == "__main__":
    unittest.main()
