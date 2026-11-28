"""Export saved notebook figures without executing or modifying the research.

Run from any directory with Python's standard library. Notebook cell indices
are zero-based; only existing image/png outputs are exported.
"""
import base64
import hashlib
import json
from pathlib import Path

SOURCE = Path(__file__).resolve().parent
DESTINATION = SOURCE.parents[1] / "src/assets/writing/pokemon-coupon-collector"


def main():
    notebook_path = SOURCE / "simulation.ipynb"
    notebook = json.loads(notebook_path.read_text(encoding="utf-8"))
    DESTINATION.mkdir(parents=True, exist_ok=True)
    manifest_path = SOURCE / "article-assets-manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}
    manifest.update({"notebook_sha256": hashlib.sha256(notebook_path.read_bytes()).hexdigest(), "figures": []})
    # Cell 10 is historical: never restore its imputed-model comparison over
    # the current complete-count figure. Regenerate comparisons with the CDF script.
    for cell_index, name in [(4, "baseline-histogram"), (8, "convergence-confidence")]:
        output = next(item for item in notebook["cells"][cell_index]["outputs"] if "image/png" in item.get("data", {}))
        encoded = output["data"]["image/png"]
        if isinstance(encoded, list):
            encoded = "".join(encoded)
        data = base64.b64decode(encoded)
        assert data.startswith(b"\x89PNG\r\n\x1a\n")
        (DESTINATION / f"{name}.png").write_bytes(data)
        manifest["figures"].append({"file": f"{name}.png", "cell": cell_index, "sha256": hashlib.sha256(data).hexdigest()})
    (SOURCE / "article-assets-manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print("Exported two original baseline figures; current comparisons were preserved. No simulation executed.")


if __name__ == "__main__":
    main()
