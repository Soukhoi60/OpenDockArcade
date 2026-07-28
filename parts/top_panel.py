"""
OpenDock Arcade
Parametric modular top panel
"""

from __future__ import annotations

import cadquery as cq

from config import cabinet
from core.frame import Frame


class TopPanel:
    """
    Panneau supérieur nervuré en deux modules imprimables.

    Repère utilisé :

    - X : largeur de la borne ;
    - Y : profondeur du panneau ;
    - Z : épaisseur vers l'intérieur de la borne.

    La face extérieure repose sur le plan Z = 0 afin que chaque module
    soit imprimable sans support.
    """

    VERSION = "1.1"

    _BOOLEAN_MARGIN = 0.2

    def _validate_parameters(self) -> None:
        """Vérifie la cohérence des dimensions et des interfaces."""

        if cabinet.top_panel_width <= 0.0:
            raise ValueError(
                "top_panel_width doit être supérieur à zéro."
            )

        if cabinet.top_panel_depth <= 0.0:
            raise ValueError(
                "top_panel_depth doit être supérieur à zéro."
            )

        expected_width = cabinet.base_width

        if abs(
            cabinet.top_panel_width
            - expected_width
        ) > 0.01:
            raise ValueError(
                "top_panel_width doit correspondre à l'espace "
                "entre les deux flancs."
            )

        expected_depth = (
            cabinet.side_panel_depth
            - cabinet.side_panel_top_front_x
        )

        if abs(
            cabinet.top_panel_depth
            - expected_depth
        ) > 0.01:
            raise ValueError(
                "top_panel_depth doit correspondre à la zone "
                "supérieure des flancs."
            )

        if not (
            0.0
            < cabinet.top_panel_skin_thickness
            <= cabinet.top_panel_thickness
        ):
            raise ValueError(
                "top_panel_skin_thickness doit être comprise entre "
                "zéro et top_panel_thickness."
            )

        if not (
            0.0
            < cabinet.top_panel_frame_width
            < min(
                cabinet.top_panel_width,
                cabinet.top_panel_depth,
            )
            / 2.0
        ):
            raise ValueError(
                "top_panel_frame_width est incompatible avec "
                "les dimensions du panneau."
            )

        if cabinet.top_panel_rib_width <= 0.0:
            raise ValueError(
                "top_panel_rib_width doit être supérieur à zéro."
            )

        if not (
            0.0
            < cabinet.top_panel_split_gap
            < cabinet.top_panel_width
        ):
            raise ValueError(
                "top_panel_split_gap doit rester inférieur "
                "à la largeur du panneau."
            )

        if (
            cabinet.top_panel_width / 2.0
            - cabinet.top_panel_split_gap / 2.0
            > 256.0
        ):
            raise ValueError(
                "Un module du panneau supérieur dépasse "
                "la largeur du plateau Bambu Lab A1."
            )

        if cabinet.top_panel_depth > 256.0:
            raise ValueError(
                "Le panneau supérieur dépasse la profondeur "
                "du plateau Bambu Lab A1."
            )

        if (
            cabinet.joiner_hole_spacing
            >= cabinet.top_panel_width
        ):
            raise ValueError(
                "L'entraxe des plaques de jonction dépasse "
                "la largeur du panneau."
            )

        if not (
            0.0
            < cabinet.top_panel_mount_insert_depth
            < cabinet.top_panel_mount_boss_depth
        ):
            raise ValueError(
                "La profondeur des inserts latéraux doit rester "
                "inférieure à celle des bossages."
            )

        if (
            cabinet.top_panel_mount_insert_diameter
            + 4.0
            > cabinet.top_panel_mount_boss_height
        ):
            raise ValueError(
                "La hauteur des bossages latéraux est insuffisante "
                "autour des inserts."
            )

    def _joiner_boss_positions(
        self,
    ) -> list[tuple[float, float]]:
        """Retourne les quatre inserts de jonction centrale."""

        half_spacing = (
            cabinet.joiner_hole_spacing / 2.0
        )

        return [
            (x, y)
            for y in (
                -cabinet.top_panel_joiner_y,
                cabinet.top_panel_joiner_y,
            )
            for x in (
                -half_spacing,
                half_spacing,
            )
        ]

    def _side_mount_positions(
        self,
    ) -> list[tuple[float, float]]:
        """Retourne les quatre fixations entre panneau et flancs."""

        mount_y = (
            cabinet.top_panel_depth / 2.0
            - cabinet.top_panel_mount_offset
        )

        return [
            (side, y)
            for side in (-1.0, 1.0)
            for y in (-mount_y, mount_y)
        ]

    def _build_skin_and_grid(self) -> Frame:
        """Construit la peau, le cadre périphérique et les nervures."""

        width = cabinet.top_panel_width
        depth = cabinet.top_panel_depth
        thickness = cabinet.top_panel_thickness
        frame_width = cabinet.top_panel_frame_width
        rib_width = cabinet.top_panel_rib_width

        frame = (
            Frame()
            .create_base(
                width,
                depth,
                cabinet.top_panel_skin_thickness,
            )
        )

        inner_width = width - 2.0 * frame_width
        inner_depth = depth - 2.0 * frame_width

        for y in (
            -depth / 2.0 + frame_width / 2.0,
            depth / 2.0 - frame_width / 2.0,
        ):
            frame.add_box(
                x=0.0,
                y=y,
                z=0.0,
                width=width,
                depth=frame_width,
                height=thickness,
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
                depth=inner_depth,
                height=thickness,
            )

        for y in (
            -cabinet.top_panel_joiner_y,
            cabinet.top_panel_joiner_y,
        ):
            frame.add_box(
                x=0.0,
                y=y,
                z=0.0,
                width=inner_width,
                depth=rib_width,
                height=thickness,
            )

        longitudinal_x = width / 4.0

        for x in (
            -longitudinal_x,
            longitudinal_x,
        ):
            frame.add_box(
                x=x,
                y=0.0,
                z=0.0,
                width=rib_width,
                depth=inner_depth,
                height=thickness,
            )

        return frame

    def _add_joiner_bosses(
        self,
        frame: Frame,
    ) -> None:
        """Ajoute les bossages des deux plaques centrales."""

        for x, y in self._joiner_boss_positions():
            frame.add_cylinder(
                x=x,
                y=y,
                z=0.0,
                diameter=(
                    cabinet.top_panel_joiner_boss_diameter
                ),
                height=(
                    cabinet.top_panel_joiner_boss_height
                ),
            )

    def _cut_joiner_insert_pockets(
        self,
        frame: Frame,
    ) -> None:
        """Ouvre les logements d'inserts depuis la face intérieure."""

        pocket_z = (
            cabinet.top_panel_joiner_boss_height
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
        """Ajoute quatre blocs recevant les inserts latéraux."""

        width = cabinet.top_panel_width
        boss_depth = cabinet.top_panel_mount_boss_depth

        for side, y in self._side_mount_positions():
            x = side * (
                width / 2.0
                - boss_depth / 2.0
            )

            frame.add_box(
                x=x,
                y=y,
                z=0.0,
                width=boss_depth,
                depth=cabinet.top_panel_mount_boss_width,
                height=cabinet.top_panel_mount_boss_height,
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
            cq.Vector(
                start_x,
                y,
                z,
            ),
            cq.Vector(
                direction_x,
                0.0,
                0.0,
            ),
        )

        return cq.Workplane(obj=solid)

    def _cut_side_mount_insert_pockets(
        self,
        frame: Frame,
    ) -> None:
        """Ouvre les logements d'inserts depuis les chants latéraux."""

        width = cabinet.top_panel_width
        height = cabinet.top_panel_mount_boss_height
        depth = cabinet.top_panel_mount_insert_depth

        for side, y in self._side_mount_positions():
            cutter = self._make_x_cylinder(
                start_x=(
                    side
                    * (
                        width / 2.0
                        + self._BOOLEAN_MARGIN
                    )
                ),
                y=y,
                z=height / 2.0,
                diameter=(
                    cabinet.top_panel_mount_insert_diameter
                ),
                length=(
                    depth
                    + 2.0 * self._BOOLEAN_MARGIN
                ),
                direction_x=-side,
            )

            frame.cut_solid(cutter)

    def build_full(self) -> cq.Workplane:
        """Construit le panneau supérieur complet."""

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
        """Construit le volume d'extraction d'un demi-panneau."""

        cutter_height = (
            cabinet.top_panel_mount_boss_height
            + 2.0
        )

        return (
            cq.Workplane("XY")
            .box(
                width,
                cabinet.top_panel_depth + 2.0,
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
        """Découpe le panneau en deux modules imprimables."""

        full_panel = self.build_full()

        half_width = cabinet.top_panel_width / 2.0
        half_gap = cabinet.top_panel_split_gap / 2.0

        module_width = half_width - half_gap
        center_x = (
            cabinet.top_panel_width / 4.0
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
        """Retourne le panneau supérieur complet."""

        return self.build_full()
