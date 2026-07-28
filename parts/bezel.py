"""
OpenDock Arcade
Removable two-part laptop screen bezel
"""

from __future__ import annotations

import cadquery as cq

from config import cabinet, laptop


class Bezel:
    """
    Cadre amovible autour de la zone visible de l'ecran.

    La face visible repose sur Z = 0. Le cadre se developpe vers
    l'ecran suivant Z positif et reste demontable depuis les flancs.
    """

    VERSION = "1.0"

    _BOOLEAN_MARGIN = 0.2

    def _window_dimensions(self) -> tuple[float, float]:
        """Retourne la largeur et la hauteur de la fenetre visible."""

        clearance = cabinet.bezel_window_clearance

        return (
            laptop.visible_screen_width
            + 2.0 * clearance,
            laptop.visible_screen_height
            + 2.0 * clearance,
        )

    def _rail_center_y(self) -> float:
        """Retourne la position des jonctions haute et basse."""

        _, window_height = self._window_dimensions()

        return (
            cabinet.bezel_panel_height / 2.0
            + window_height / 2.0
        ) / 2.0

    def _joiner_insert_positions(
        self,
    ) -> list[tuple[float, float]]:
        """Retourne les quatre inserts des deux jonctions."""

        half_spacing = (
            cabinet.bezel_joiner_hole_spacing / 2.0
        )
        rail_y = self._rail_center_y()

        return [
            (x, y)
            for y in (-rail_y, rail_y)
            for x in (-half_spacing, half_spacing)
        ]

    def _side_mount_positions(
        self,
    ) -> list[tuple[float, float]]:
        """Retourne les quatre fixations laterales."""

        return [
            (side, y)
            for side in (-1.0, 1.0)
            for y in (
                -cabinet.bezel_side_mount_offset,
                cabinet.bezel_side_mount_offset,
            )
        ]

    def _validate_parameters(self) -> None:
        """Verifie l'enveloppe, la fenetre et les interfaces."""

        if abs(
            cabinet.bezel_panel_width
            - cabinet.base_width
        ) > 0.01:
            raise ValueError(
                "bezel_panel_width doit correspondre a "
                "l'espace interieur entre les flancs."
            )

        window_width, window_height = (
            self._window_dimensions()
        )

        if (
            window_width >= cabinet.bezel_panel_width
            or window_height >= cabinet.bezel_panel_height
        ):
            raise ValueError(
                "La fenetre visible depasse l'enveloppe du bezel."
            )

        top_rail = (
            cabinet.bezel_panel_height
            - window_height
        ) / 2.0

        if (
            cabinet.bezel_joiner_width
            + 2.0 * cabinet.bezel_joiner_recess_clearance
            >= top_rail
        ):
            raise ValueError(
                "Les plaques de jonction sont trop larges "
                "pour les traverses du bezel."
            )

        remaining_depth = (
            cabinet.bezel_panel_depth
            - cabinet.bezel_joiner_thickness
        )

        if (
            cabinet.bezel_joiner_insert_depth
            >= remaining_depth
        ):
            raise ValueError(
                "La profondeur des inserts de jonction est invalide."
            )

        module_width = (
            cabinet.bezel_panel_width / 2.0
            - cabinet.bezel_panel_split_gap / 2.0
        )

        if (
            module_width > 256.0
            or cabinet.bezel_panel_height > 256.0
        ):
            raise ValueError(
                "Un module du bezel depasse le plateau Bambu Lab A1."
            )

    def _build_frame(self) -> cq.Workplane:
        """Construit le cadre plan et sa fenetre."""

        window_width, window_height = (
            self._window_dimensions()
        )

        frame = (
            cq.Workplane("XY")
            .box(
                cabinet.bezel_panel_width,
                cabinet.bezel_panel_height,
                cabinet.bezel_panel_depth,
                centered=(True, True, False),
            )
        )

        window = (
            cq.Workplane("XY")
            .box(
                window_width,
                window_height,
                (
                    cabinet.bezel_panel_depth
                    + 2.0 * self._BOOLEAN_MARGIN
                ),
                centered=(True, True, False),
            )
            .translate(
                (
                    0.0,
                    0.0,
                    -self._BOOLEAN_MARGIN,
                )
            )
        )

        return frame.cut(window)

    def _add_side_mount_bosses(
        self,
        bezel: cq.Workplane,
    ) -> cq.Workplane:
        """Ajoute les blocs d'inserts contre les flancs."""

        result = bezel
        boss_width = cabinet.bezel_side_mount_boss_width

        for side, y in self._side_mount_positions():
            boss = (
                cq.Workplane("XY")
                .box(
                    boss_width,
                    cabinet.bezel_side_mount_boss_height,
                    cabinet.bezel_side_mount_boss_depth,
                    centered=(True, True, False),
                )
                .translate(
                    (
                        side * (
                            cabinet.bezel_panel_width / 2.0
                            - boss_width / 2.0
                        ),
                        y,
                        0.0,
                    )
                )
            )

            result = result.union(boss)

        return result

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
        """Construit un cylindre oriente suivant l'axe X."""

        solid = cq.Solid.makeCylinder(
            diameter / 2.0,
            length,
            cq.Vector(start_x, y, z),
            cq.Vector(direction_x, 0.0, 0.0),
        )

        return cq.Workplane(obj=solid)

    def _cut_side_mount_pockets(
        self,
        bezel: cq.Workplane,
    ) -> cq.Workplane:
        """Ouvre les inserts depuis les chants lateraux."""

        result = bezel
        width = cabinet.bezel_panel_width
        boss_depth = cabinet.bezel_side_mount_boss_depth

        for side, y in self._side_mount_positions():
            cutter = self._make_x_cylinder(
                start_x=side * (
                    width / 2.0
                    + self._BOOLEAN_MARGIN
                ),
                y=y,
                z=boss_depth / 2.0,
                diameter=(
                    cabinet.bezel_side_mount_insert_diameter
                ),
                length=(
                    cabinet.bezel_side_mount_insert_depth
                    + 2.0 * self._BOOLEAN_MARGIN
                ),
                direction_x=-side,
            )

            result = result.cut(cutter)

        return result

    def _cut_joiner_recesses(
        self,
        bezel: cq.Workplane,
    ) -> cq.Workplane:
        """Encastre les deux plaques sur la face visible."""

        result = bezel
        clearance = (
            cabinet.bezel_joiner_recess_clearance
        )

        for y in (
            -self._rail_center_y(),
            self._rail_center_y(),
        ):
            recess = (
                cq.Workplane("XY")
                .box(
                    cabinet.bezel_joiner_length
                    + 2.0 * clearance,
                    cabinet.bezel_joiner_width
                    + 2.0 * clearance,
                    cabinet.bezel_joiner_thickness
                    + self._BOOLEAN_MARGIN,
                    centered=(True, True, False),
                )
                .translate(
                    (
                        0.0,
                        y,
                        -self._BOOLEAN_MARGIN,
                    )
                )
            )

            result = result.cut(recess)

        return result

    def _cut_joiner_insert_pockets(
        self,
        bezel: cq.Workplane,
    ) -> cq.Workplane:
        """Ouvre les inserts depuis le fond des encastrements."""

        result = bezel
        pocket_z = (
            cabinet.bezel_joiner_thickness
            - self._BOOLEAN_MARGIN
        )

        for x, y in self._joiner_insert_positions():
            pocket = (
                cq.Workplane("XY")
                .center(x, y)
                .circle(
                    cabinet.bezel_joiner_insert_diameter / 2.0
                )
                .extrude(
                    cabinet.bezel_joiner_insert_depth
                    + 2.0 * self._BOOLEAN_MARGIN
                )
                .translate(
                    (
                        0.0,
                        0.0,
                        pocket_z,
                    )
                )
            )

            result = result.cut(pocket)

        return result

    def build_full(self) -> cq.Workplane:
        """Construit le bezel complet avant decoupage."""

        self._validate_parameters()

        bezel = self._build_frame()
        bezel = self._add_side_mount_bosses(bezel)
        bezel = self._cut_side_mount_pockets(bezel)
        bezel = self._cut_joiner_recesses(bezel)
        bezel = self._cut_joiner_insert_pockets(bezel)

        return bezel.clean()

    def _module_cutter(
        self,
        *,
        center_x: float,
        width: float,
    ) -> cq.Workplane:
        """Construit le volume d'extraction d'un demi-bezel."""

        return (
            cq.Workplane("XY")
            .box(
                width,
                cabinet.bezel_panel_height + 2.0,
                cabinet.bezel_side_mount_boss_depth + 2.0,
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
        """Decoupe le bezel en deux modules imprimables."""

        full_bezel = self.build_full()

        half_width = cabinet.bezel_panel_width / 2.0
        half_gap = cabinet.bezel_panel_split_gap / 2.0
        module_width = half_width - half_gap
        center_x = (
            cabinet.bezel_panel_width / 4.0
            + half_gap / 2.0
        )

        modules = {
            "left": full_bezel.intersect(
                self._module_cutter(
                    center_x=-center_x,
                    width=module_width,
                )
            ),
            "right": full_bezel.intersect(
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
        """Retourne le bezel complet."""

        return self.build_full()


class BezelJoiner:
    """Plaque encastree reunissant les deux demi-bezels."""

    VERSION = "1.0"

    _BOOLEAN_MARGIN = 0.2

    def build(self) -> cq.Workplane:
        """Construit une plaque avec deux passages de vis M3."""

        joiner = (
            cq.Workplane("XY")
            .box(
                cabinet.bezel_joiner_length,
                cabinet.bezel_joiner_width,
                cabinet.bezel_joiner_thickness,
                centered=(True, True, False),
            )
        )

        half_spacing = (
            cabinet.bezel_joiner_hole_spacing / 2.0
        )

        for x in (-half_spacing, half_spacing):
            through_hole = (
                cq.Workplane("XY")
                .center(x, 0.0)
                .circle(
                    cabinet.bezel_joiner_screw_diameter / 2.0
                )
                .extrude(
                    cabinet.bezel_joiner_thickness
                    + 2.0 * self._BOOLEAN_MARGIN
                )
                .translate(
                    (
                        0.0,
                        0.0,
                        -self._BOOLEAN_MARGIN,
                    )
                )
            )

            head_pocket = (
                cq.Workplane("XY")
                .center(x, 0.0)
                .circle(
                    cabinet.bezel_joiner_screw_head_diameter / 2.0
                )
                .extrude(
                    cabinet.bezel_joiner_screw_head_depth
                    + self._BOOLEAN_MARGIN
                )
                .translate(
                    (
                        0.0,
                        0.0,
                        (
                            cabinet.bezel_joiner_thickness
                            - cabinet.bezel_joiner_screw_head_depth
                        ),
                    )
                )
            )

            joiner = (
                joiner
                .cut(through_hole)
                .cut(head_pocket)
            )

        return joiner.clean()
