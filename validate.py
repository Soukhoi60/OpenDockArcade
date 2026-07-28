"""Validation de la livraison CAO OpenDock Arcade."""

from __future__ import annotations

import csv
from pathlib import Path

import cadquery as cq

from generate import validate_fastener_plan


ROOT = Path(__file__).resolve().parent
OUTPUT_DIRECTORY = ROOT / "output"
PRINT_LIST = OUTPUT_DIRECTORY / "docs" / "print_list.csv"
EXPECTED_STEP_COUNT = 48
BUILD_PLATE_SIZE = 256.0
TOLERANCE = 0.01


def validate_step_files() -> list[Path]:
    """Réimporte tous les STEP et contrôle leur intégrité."""
    step_files = sorted(OUTPUT_DIRECTORY.rglob("*.step"))
    if len(step_files) != EXPECTED_STEP_COUNT:
        raise RuntimeError(
            f"{len(step_files)} STEP trouvés, {EXPECTED_STEP_COUNT} attendus."
        )

    for step_file in step_files:
        model = cq.importers.importStep(str(step_file))
        solids = model.solids().vals()
        if len(solids) != 1:
            raise RuntimeError(
                f"{step_file.relative_to(ROOT)} contient {len(solids)} solides."
            )
        if not solids[0].isValid():
            raise RuntimeError(f"{step_file.relative_to(ROOT)} est invalide.")

    return step_files


def printable_step_files() -> set[Path]:
    """Résout les motifs STL de la liste d'impression vers leurs STEP source."""
    if not PRINT_LIST.exists():
        raise RuntimeError("La liste d'impression est absente.")

    files: set[Path] = set()
    with PRINT_LIST.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream, delimiter=";"):
            stl_pattern = row["Fichier STL"].strip()
            step_pattern = str(Path(stl_pattern).with_suffix(".step")).replace("\\", "/")
            matches = list(OUTPUT_DIRECTORY.glob(step_pattern))
            if not matches:
                raise RuntimeError(
                    f"Aucun STEP ne correspond à {stl_pattern!r} dans print_list.csv."
                )
            files.update(matches)
    return files


def validate_build_plate(step_files: set[Path]) -> None:
    """Vérifie l'encombrement maximal des pièces déclarées imprimables."""
    for step_file in sorted(step_files):
        model = cq.importers.importStep(str(step_file))
        box = model.val().BoundingBox()
        dimensions = (box.xlen, box.ylen, box.zlen)
        if max(dimensions) > BUILD_PLATE_SIZE + TOLERANCE:
            relative = step_file.relative_to(ROOT)
            formatted = " × ".join(f"{value:.2f}" for value in dimensions)
            raise RuntimeError(
                f"{relative} dépasse le plateau {BUILD_PLATE_SIZE:.0f} mm : "
                f"{formatted} mm."
            )


def main() -> None:
    validate_fastener_plan()
    step_files = validate_step_files()
    printable = printable_step_files()
    validate_build_plate(printable)
    print(
        f"Validation réussie : {len(step_files)} STEP valides, "
        f"{len(printable)} pièces imprimables compatibles "
        f"{BUILD_PLATE_SIZE:.0f} × {BUILD_PLATE_SIZE:.0f} mm."
    )


if __name__ == "__main__":
    main()
