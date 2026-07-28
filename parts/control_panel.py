"""
OpenDock Arcade
Parametric two-player control panel
"""

from __future__ import annotations

import cadquery as cq

from config import cabinet
from core.frame import Frame
from core.placement import control_panel_length


class ControlPanel:
    """
    Surface de jeu vierge et nervurée en deux modules imprimables.

    La face visible repose sur le plan Z = 0. Les renforts, bossages
    et logements d'inserts se trouvent sur la face intérieure.
    Les contrôleurs sont des périphériques USB déportés et ne
    nécessitent aucun perçage dans cette pièce.
    """

    VERSION = "1.0"

    _BOOLEAN_MARGIN = 0.2

    def _panel_length(self) -> float:
        """Retourne la longueur réelle du panel incliné."""

        return control_panel_length()

    def _validate_parameters(self) -> None:
        """Vérifie les dimensions, commandes et interfaces."""

        expected_width = cabinet.base_width

        if abs(
            cabinet.control_panel_width
            - expected_width
        ) > 0.01:
            raise ValueError(
                "control_panel_width doit correspondre à l'espace "
                "entre les deux flancs."
            )

        if not (
            0.0
            < cabinet.control_panel_skin_thickness
            <= cabinet.control_panel_structure_height
        ):
            raise ValueError(
                "L'épaisseur de peau du panel est invalide."
            )

        if not (
            0.0
            < cabinet.control_panel_frame_width
            < self._panel_length() / 2.0
        ):
            raise ValueError(
                "La largeur du cadre du panel est invalide."
            )

        if cabinet.control_panel_rib_width <= 0.0:
            raise ValueError(
                "control_panel_rib_width doit être supérieur à zéro."
            )

        module_width = (
            cabinet.control_panel_width / 2.0
            - cabinet.control_panel_split_gap / 2.0
        )

        if (
            module_width > 256.0
            or self._panel_length() > 256.0
        ):
            raise ValueError(
                "Un module du panel dépasse le plateau Bambu Lab A1."
            )

        if not (
            0.0
            < cabinet.control_panel_mount_insert_depth
            < cabinet.control_panel_mount_boss_depth
        ):
            raise ValueError(
                "La profondeur des inserts latéraux est invalide."
            )

    def _joiner_boss_positions(
        self,
    ) -> list[tuple[float, float]]:
        """Retourne les quatre inserts des plaques centrales."""

        half_spacing = (
            cabinet.joiner_hole_spacing / 2.0
        )

        return [
            (x, y)
            for y in (
                -cabinet.control_panel_joiner_y,
                cabinet.control_panel_joiner_y,
            )
            for x in (
                -half_spacing,
                half_spacing,
            )
        ]

    def _side_mount_positions(
        self,
    ) -> list[tuple[float, float]]:
        """Retourne les quatre fixations vers les flancs."""

        mount_y = (
            self._panel_length() / 2.0
            - cabinet.control_panel_mount_offset
        )

        return [
            (side, y)
            for side in (-1.0, 1.0)
            for y in (-mount_y, mount_y)
        ]

    def _build_skin_and_grid(self) -> Frame:
        """Construit la peau, le cadre et la grille porteuse."""

        width = cabinet.control_panel_width
        length = self._panel_length()
        height = cabinet.control_panel_structure_height
        frame_width = cabinet.control_panel_frame_width
        rib_width = cabinet.control_panel_rib_width

        frame = (
            Frame()
            .create_base(
                width,
                length,
                cabinet.control_panel_skin_thickness,
            )
        )

        inner_width = width - 2.0 * frame_width
        inner_length = length - 2.0 * frame_width

        for y in (
            -length / 2.0 + frame_width / 2.0,
            length / 2.0 - frame_width / 2.0,
        ):
            frame.add_box(
                x=0.0,
                y=y,
                z=0.0,
                width=width,
                depth=frame_width,
                height=height,
            )

        for x in (
            -width / 2.0 + frame_width / 2.0,
            width / 2.0 - frame_width / 2.0,
        ):
            frame.add_box(
                x=x,
                y=0.0,
                z=0.0,
                width=frame_width,
                depth=inner_length,
                height=height,
            )

        for y in (
            -cabinet.control_panel_joiner_y,
            cabinet.control_panel_joiner_y,
        ):
            frame.add_box(
                x=0.0,
                y=y,
                z=0.0,
                width=inner_width,
                depth=rib_width,
                height=height,
            )

        for x in (
            -width / 4.0,
            width / 4.0,
        ):
            frame.add_box(
                x=x,
                y=0.0,
                z=0.0,
                width=rib_width,
                depth=inner_length,
                height=height,
            )

        return frame

    def _add_joiner_bosses(
        self,
        frame: Frame,
    ) -> None:
        """Ajoute les bossages des plaques centrales."""

        for x, y in self._joiner_boss_positions():
            frame.add_cylinder(
                x=x,
                y=y,
                z=0.0,
                diameter=(
                    cabinet.control_panel_joiner_boss_diameter
                ),
                height=(
                    cabinet.control_panel_joiner_boss_height
                ),
            )

    def _cut_joiner_insert_pockets(
        self,
        frame: Frame,
    ) -> None:
        """Découpe les inserts des plaques centrales."""

        pocket_z = (
            cabinet.control_panel_joiner_boss_height
            - cabinet.joiner_insert_depth
            - self._BOOLEAN_MARGIN / 2.0
        )

        for x, y in self._joiner_boss_positions():
            frame.cut_cylinder(
                x=x,
                y=y,
                z=pocket_z,
                diameter=cabinet.joiner_insert_diameter,
                depth=(
                    cabinet.joiner_insert_depth
                    + self._BOOLEAN_MARGIN
                ),
            )

    def _add_side_mount_bosses(
        self,
        frame: Frame,
    ) -> None:
        """Ajoute les quatre bossages de fixation latérale."""

        width = cabinet.control_panel_width
        boss_depth = cabinet.control_panel_mount_boss_depth

        for side, y in self._side_mount_positions():
            frame.add_box(
                x=side * (
                    width / 2.0
                    - boss_depth / 2.0
                ),
                y=y,
                z=0.0,
                width=boss_depth,
                depth=cabinet.control_panel_mount_boss_width,
                height=cabinet.control_panel_mount_boss_height,
            )

    def _make_x_cylinder(
        self,
        *,
        start_x: float,
        y: float,
        z: float,
        diameter: float,
        length: float,
        direction_x: float,
    ) -> cq.Workplane:
        """Construit un cylindre orienté suivant l'axe X."""

        solid = cq.Solid.makeCylinder(
            diameter / 2.0,
            length,
            cq.Vector(start_x, y, z),
            cq.Vector(direction_x, 0.0, 0.0),
        )

        return cq.Workplane(obj=solid)

    def _cut_side_mount_insert_pockets(
        self,
        frame: Frame,
    ) -> None:
        """Ouvre les inserts depuis les chants latéraux."""

        width = cabinet.control_panel_width
        height = cabinet.control_panel_mount_boss_height

        for side, y in self._side_mount_positions():
            cutter = self._make_x_cylinder(
                start_x=side * (
                    width / 2.0
                    + self._BOOLEAN_MARGIN
                ),
                y=y,
                z=height / 2.0,
                diameter=(
                    cabinet.control_panel_mount_insert_diameter
                ),
                length=(
                    cabinet.control_panel_mount_insert_depth
                    + 2.0 * self._BOOLEAN_MARGIN
                ),
                direction_x=-side,
            )

            frame.cut_solid(cutter)

    def build_full(self) -> cq.Workplane:
        """Construit le panel de contrôle complet."""

        self._validate_parameters()

        frame = self._build_skin_and_grid()

        self._add_joiner_bosses(frame)
        self._add_side_mount_bosses(frame)

        self._cut_joiner_insert_pockets(frame)
        self._cut_side_mount_insert_pockets(frame)

        return frame.clean().build()

    def _module_cutter(
        self,
        *,
        center_x: float,
        width: float,
    ) -> cq.Workplane:
        """Construit le volume d'extraction d'un demi-panel."""

        cutter_height = (
            cabinet.control_panel_mount_boss_height
            + 2.0
        )

        return (
            cq.Workplane("XY")
            .box(
                width,
                self._panel_length() + 2.0,
                cutter_height,
                centered=(True, True, False),
            )
            .translate(
                (
                    center_x,
                    0.0,
                    -1.0,
                )
            )
        )

    def build_modules(
        self,
    ) -> dict[str, cq.Workplane]:
        """Découpe le panel en deux modules imprimables."""

        full_panel = self.build_full()

        half_width = cabinet.control_panel_width / 2.0
        half_gap = cabinet.control_panel_split_gap / 2.0
        module_width = half_width - half_gap
        center_x = (
            cabinet.control_panel_width / 4.0
            + half_gap / 2.0
        )

        modules = {
            "left": full_panel.intersect(
                self._module_cutter(
                    center_x=-center_x,
                    width=module_width,
                )
            ),
            "right": full_panel.intersect(
                self._module_cutter(
                    center_x=center_x,
                    width=module_width,
                )
            ),
        }

        return {
            name: model.clean()
            for name, model in modules.items()
        }

    def build(self) -> cq.Workplane:
        """Retourne le panel de contrôle complet."""

        return self.build_full()
