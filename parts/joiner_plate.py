"""
OpenDock Arcade
Modular chassis joining plates
"""

from __future__ import annotations

import cadquery as cq

from config import cabinet


class JoinerPlate:
    """
    Plaque d'assemblage placée sous le châssis.

    Deux orientations sont disponibles :
    - horizontal : liaison gauche/droite ;
    - vertical : liaison avant/arrière.
    """

    VERSION = "1.1"

    _MIN_WEB_WIDTH = 12.0
    _TRANSITION_FILLET = 2.0

    def __init__(self, orientation: str = "horizontal") -> None:
        if orientation not in {"horizontal", "vertical"}:
            raise ValueError(
                "L'orientation doit être 'horizontal' ou 'vertical'."
            )

        self.orientation = orientation

    def _dimensions(self) -> tuple[float, float]:
        """Retourne la largeur X et la profondeur Y."""

        if self.orientation == "horizontal":
            return (
                cabinet.joiner_plate_length,
                cabinet.joiner_plate_width,
            )

        return (
            cabinet.joiner_plate_width,
            cabinet.joiner_plate_length,
        )

    def _hole_positions(self) -> list[tuple[float, float]]:
        """Retourne les positions des deux vis."""

        half_spacing = cabinet.joiner_hole_spacing / 2.0

        if self.orientation == "horizontal":
            return [
                (-half_spacing, 0.0),
                (half_spacing, 0.0),
            ]

        return [
            (0.0, -half_spacing),
            (0.0, half_spacing),
        ]

    def _validate_parameters(self) -> None:
        """Vérifie les dimensions et les interfaces de la plaque."""

        if cabinet.joiner_plate_length <= 0.0:
            raise ValueError(
                "joiner_plate_length doit être supérieur à zéro."
            )

        if cabinet.joiner_plate_width <= 0.0:
            raise ValueError(
                "joiner_plate_width doit être supérieur à zéro."
            )

        if cabinet.joiner_plate_thickness <= 0.0:
            raise ValueError(
                "joiner_plate_thickness doit être supérieur à zéro."
            )

        if cabinet.joiner_hole_spacing <= 0.0:
            raise ValueError(
                "joiner_hole_spacing doit être supérieur à zéro."
            )

        if (
            cabinet.joiner_hole_spacing
            + cabinet.joiner_plate_width
            > cabinet.joiner_plate_length
        ):
            raise ValueError(
                "Les bossages dépassent la longueur de la plaque."
            )

        if not (
            0.0
            < cabinet.joiner_screw_head_depth
            < cabinet.joiner_plate_thickness
        ):
            raise ValueError(
                "joiner_screw_head_depth doit rester inférieur "
                "à l'épaisseur de la plaque."
            )

    def _web_width(self) -> float:
        """Retourne la largeur de l'âme centrale porteuse."""

        return min(
            cabinet.joiner_plate_width,
            max(
                self._MIN_WEB_WIDTH,
                cabinet.joiner_plate_width * 2.0 / 3.0,
            ),
        )

    def _build_reinforced_body(self) -> cq.Workplane:
        """
        Construit deux bossages reliés par une âme centrale.

        Les bossages conservent la largeur et la longueur maximales
        de la plaque V1.0. Seules les zones peu sollicitées sont
        supprimées.
        """

        web_width = self._web_width()
        thickness = cabinet.joiner_plate_thickness

        if self.orientation == "horizontal":
            web_x = cabinet.joiner_hole_spacing
            web_y = web_width
        else:
            web_x = web_width
            web_y = cabinet.joiner_hole_spacing

        body = (
            cq.Workplane("XY")
            .box(
                web_x,
                web_y,
                thickness,
                centered=(True, True, False),
            )
        )

        for x, y in self._hole_positions():
            boss = (
                cq.Workplane("XY")
                .center(x, y)
                .circle(
                    cabinet.joiner_plate_width / 2.0
                )
                .extrude(thickness)
            )

            body = body.union(boss)

        maximum_fillet = min(
            self._TRANSITION_FILLET,
            thickness / 2.0 - 0.2,
        )

        if maximum_fillet > 0.0:
            body = (
                body
                .edges("|Z")
                .fillet(maximum_fillet)
            )

        return body.clean()

    def build(self) -> cq.Workplane:
        """Construit la plaque avec trous et logements de têtes de vis."""

        self._validate_parameters()

        plate = self._build_reinforced_body()

        for x, y in self._hole_positions():
            # Trou traversant pour la vis M3.
            through_hole = (
                cq.Workplane("XY")
                .center(x, y)
                .circle(cabinet.joiner_screw_diameter / 2.0)
                .extrude(
                    cabinet.joiner_plate_thickness + 0.4
                )
                .translate((0, 0, -0.2))
            )

            plate = plate.cut(through_hole)

            # Logement de la tête de vis sous la plaque.
            head_pocket = (
                cq.Workplane("XY")
                .center(x, y)
                .circle(
                    cabinet.joiner_screw_head_diameter / 2.0
                )
                .extrude(
                    cabinet.joiner_screw_head_depth + 0.2
                )
                .translate((0, 0, -0.1))
            )

            plate = plate.cut(head_pocket)

        return plate.clean()
