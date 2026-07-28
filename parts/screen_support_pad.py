"""
OpenDock Arcade
Removable TPU cap for the laptop screen supports
"""

from __future__ import annotations

import cadquery as cq

from config import cabinet


class ScreenSupportPad:
    """
    Capuchon TPU qui protege le capot de l'ecran.

    La poche inferieure coiffe les deux premiers millimetres
    de la surface PETG du support existant. Aucun changement
    de l'interface mecanique du support n'est necessaire.
    """

    VERSION = "1.0"

    def build(self) -> cq.Workplane:
        """Construit un capuchon TPU imprimable a plat."""

        pocket_width = (
            cabinet.screen_support_contact_width
            + cabinet.screen_support_pad_clearance
        )
        pocket_depth = (
            cabinet.screen_support_contact_depth
            + cabinet.screen_support_pad_clearance
        )
        outer_width = (
            pocket_width
            + 2.0 * cabinet.screen_support_pad_wall
        )
        outer_depth = (
            pocket_depth
            + 2.0 * cabinet.screen_support_pad_wall
        )
        total_height = (
            cabinet.screen_support_pad_contact_thickness
            + cabinet.screen_support_pad_grip_depth
        )

        cap = (
            cq.Workplane("XY")
            .box(
                outer_width,
                outer_depth,
                total_height,
                centered=(True, True, False),
            )
        )

        pocket = (
            cq.Workplane("XY")
            .box(
                pocket_width,
                pocket_depth,
                cabinet.screen_support_pad_grip_depth + 0.2,
                centered=(True, True, False),
            )
            .translate(
                (
                    0.0,
                    0.0,
                    cabinet.screen_support_pad_contact_thickness,
                )
            )
        )

        return cap.cut(pocket).clean()
