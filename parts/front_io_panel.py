"""
OpenDock Arcade
Modular front I/O facade and removable USB insert
"""

from __future__ import annotations

import cadquery as cq

from config import cabinet
from core.frame import Frame


class FrontIOPanel:
    """
    Facade structurelle en deux modules.

    La face visible repose sur Z = 0. La structure et les logements
    d'inserts se developpent vers l'interieur de la borne.
    """

    VERSION = "1.0"

    _BOOLEAN_MARGIN = 0.2

    def _validate_parameters(self) -> None:
        """Verifie les dimensions et les interfaces mecaniques."""

        if abs(
            cabinet.front_io_panel_width
            - cabinet.base_width
        ) > 0.01:
            raise ValueError(
                "front_io_panel_width doit correspondre a "
                "l'espace interieur entre les flancs."
            )

        if not (
            0.0
            < cabinet.front_io_panel_skin_thickness
            <= cabinet.front_io_panel_structure_depth
        ):
            raise ValueError(
                "Les epaisseurs de la facade I/O sont invalides."
            )

        if (
            cabinet.front_io_insert_bay_width
            >= cabinet.front_io_insert_width
            or cabinet.front_io_insert_bay_height
            >= cabinet.front_io_insert_height
        ):
            raise ValueError(
                "L'insert I/O doit recouvrir sa baie sur les quatre cotes."
            )

        if (
            cabinet.front_io_insert_mount_x
            <= cabinet.front_io_insert_bay_width / 2.0
        ):
            raise ValueError(
                "Les vis de l'insert doivent rester hors de la baie."
            )

        module_width = (
            cabinet.front_io_panel_width / 2.0
            - cabinet.front_io_panel_split_gap / 2.0
        )

        if (
            module_width > 256.0
            or cabinet.front_io_panel_height > 256.0
        ):
            raise ValueError(
                "Un module de facade depasse le plateau Bambu Lab A1."
            )

    def _insert_mount_positions(
        self,
    ) -> list[tuple[float, float]]:
        """Retourne les deux fixations de l'insert central."""

        return [
            (-cabinet.front_io_insert_mount_x, 0.0),
            (cabinet.front_io_insert_mount_x, 0.0),
        ]

    def _build_skin(self) -> Frame:
        """Construit la peau plane de la facade."""

        return (
            Frame()
            .create_base(
                cabinet.front_io_panel_width,
                cabinet.front_io_panel_height,
                cabinet.front_io_panel_skin_thickness,
            )
        )

    def _add_side_mount_bosses(
        self,
        frame: Frame,
    ) -> None:
        """Ajoute les blocs d'inserts contre les flancs."""

        boss_depth = (
            cabinet.front_io_side_mount_boss_depth
        )

        for side in (-1.0, 1.0):
            frame.add_box(
                x=side * (
                    cabinet.front_io_panel_width / 2.0
                    - boss_depth / 2.0
                ),
                y=0.0,
                z=0.0,
                width=boss_depth,
                depth=(
                    cabinet.front_io_side_mount_boss_height
                ),
                height=(
                    cabinet.front_io_panel_structure_depth
                ),
            )

    def _add_insert_mount_bosses(
        self,
        frame: Frame,
    ) -> None:
        """Ajoute les bossages recevant l'insert amovible."""

        for x, y in self._insert_mount_positions():
            frame.add_cylinder(
                x=x,
                y=y,
                z=0.0,
                diameter=(
                    cabinet.front_io_insert_boss_diameter
                ),
                height=(
                    cabinet.front_io_insert_boss_depth
                ),
            )

    def _cut_insert_bay(
        self,
        frame: Frame,
    ) -> None:
        """Ouvre la baie centrale dans la peau."""

        cutter = (
            cq.Workplane("XY")
            .box(
                cabinet.front_io_insert_bay_width,
                cabinet.front_io_insert_bay_height,
                (
                    cabinet.front_io_panel_skin_thickness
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

        frame.cut_solid(cutter)

    def _cut_insert_pockets(
        self,
        frame: Frame,
    ) -> None:
        """Decoupe les logements d'inserts M3 depuis la face avant."""

        for x, y in self._insert_mount_positions():
            frame.cut_cylinder(
                x=x,
                y=y,
                z=-self._BOOLEAN_MARGIN,
                diameter=(
                    cabinet.front_io_insert_insert_diameter
                ),
                depth=(
                    cabinet.front_io_insert_insert_depth
                    + 2.0 * self._BOOLEAN_MARGIN
                ),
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
        frame: Frame,
    ) -> None:
        """Ouvre les logements d'inserts depuis les chants lateraux."""

        width = cabinet.front_io_panel_width
        structure_depth = (
            cabinet.front_io_panel_structure_depth
        )

        for side in (-1.0, 1.0):
            cutter = self._make_x_cylinder(
                start_x=side * (
                    width / 2.0
                    + self._BOOLEAN_MARGIN
                ),
                y=0.0,
                z=structure_depth / 2.0,
                diameter=(
                    cabinet.front_io_side_mount_insert_diameter
                ),
                length=(
                    cabinet.front_io_side_mount_insert_depth
                    + 2.0 * self._BOOLEAN_MARGIN
                ),
                direction_x=-side,
            )

            frame.cut_solid(cutter)

    def build_full(self) -> cq.Workplane:
        """Construit la facade complete avant decoupage."""

        self._validate_parameters()

        frame = self._build_skin()

        self._add_side_mount_bosses(frame)
        self._add_insert_mount_bosses(frame)

        self._cut_insert_bay(frame)
        self._cut_insert_pockets(frame)
        self._cut_side_mount_pockets(frame)

        return frame.clean().build()

    def _module_cutter(
        self,
        *,
        center_x: float,
        width: float,
    ) -> cq.Workplane:
        """Construit le volume d'extraction d'un demi-panneau."""

        return (
            cq.Workplane("XY")
            .box(
                width,
                cabinet.front_io_panel_height + 2.0,
                cabinet.front_io_panel_structure_depth + 2.0,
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
        """Decoupe la facade en deux modules imprimables."""

        full_panel = self.build_full()

        half_width = cabinet.front_io_panel_width / 2.0
        half_gap = cabinet.front_io_panel_split_gap / 2.0
        module_width = half_width - half_gap
        center_x = (
            cabinet.front_io_panel_width / 4.0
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
        """Retourne la facade complete."""

        return self.build_full()


class FrontIOInsert:
    """
    Insert central amovible.

    L'insert USB utilise une enveloppe de decoupe provisoire. Un insert
    plein est aussi exporte afin de fermer la baie tant que la reference
    exacte du connecteur n'est pas choisie.
    """

    VERSION = "1.0"

    _BOOLEAN_MARGIN = 0.2

    def _validate_parameters(self) -> None:
        """Verifie l'enveloppe des ports et des fixations."""

        if cabinet.front_io_usb_port_count != 2:
            raise ValueError(
                "La facade V1.0 est definie pour exactement deux ports USB."
            )

        ports_total_width = (
            cabinet.front_io_usb_spacing
            + cabinet.front_io_usb_cutout_width
        )

        if ports_total_width >= (
            2.0 * cabinet.front_io_insert_mount_x
            - cabinet.front_io_insert_screw_head_diameter
        ):
            raise ValueError(
                "Les decoupes USB interferent avec les vis de l'insert."
            )

        if (
            cabinet.front_io_usb_cutout_height
            >= cabinet.front_io_insert_height
        ):
            raise ValueError(
                "La hauteur des decoupes USB est invalide."
            )

    def _build_plate(self) -> cq.Workplane:
        """Construit la plaque pleine."""

        return (
            cq.Workplane("XY")
            .box(
                cabinet.front_io_insert_width,
                cabinet.front_io_insert_height,
                cabinet.front_io_insert_thickness,
                centered=(True, True, False),
            )
        )

    def _cut_mount_holes(
        self,
        insert: cq.Workplane,
    ) -> cq.Workplane:
        """Decoupe les passages et lamages des deux vis M3."""

        result = insert

        for x in (
            -cabinet.front_io_insert_mount_x,
            cabinet.front_io_insert_mount_x,
        ):
            through_hole = (
                cq.Workplane("XY")
                .center(x, 0.0)
                .circle(
                    cabinet.front_io_insert_screw_diameter / 2.0
                )
                .extrude(
                    cabinet.front_io_insert_thickness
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
                    cabinet.front_io_insert_screw_head_diameter / 2.0
                )
                .extrude(
                    cabinet.front_io_insert_screw_head_depth
                    + self._BOOLEAN_MARGIN
                )
                .translate(
                    (
                        0.0,
                        0.0,
                        (
                            cabinet.front_io_insert_thickness
                            - cabinet.front_io_insert_screw_head_depth
                        ),
                    )
                )
            )

            result = (
                result
                .cut(through_hole)
                .cut(head_pocket)
            )

        return result

    def _cut_usb_ports(
        self,
        insert: cq.Workplane,
    ) -> cq.Workplane:
        """Decoupe les deux enveloppes USB-A provisoires."""

        result = insert
        half_spacing = cabinet.front_io_usb_spacing / 2.0

        for x in (-half_spacing, half_spacing):
            cutter = (
                cq.Workplane("XY")
                .center(x, 0.0)
                .rect(
                    cabinet.front_io_usb_cutout_width,
                    cabinet.front_io_usb_cutout_height,
                )
                .extrude(
                    cabinet.front_io_insert_thickness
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

            result = result.cut(cutter)

        return result

    def build_blank(self) -> cq.Workplane:
        """Construit l'insert plein de fermeture."""

        self._validate_parameters()

        return self._cut_mount_holes(
            self._build_plate()
        ).clean()

    def build_usb(self) -> cq.Workplane:
        """Construit l'insert provisoire pour deux ports USB-A."""

        self._validate_parameters()

        return self._cut_usb_ports(
            self._cut_mount_holes(
                self._build_plate()
            )
        ).clean()

    def build(self) -> cq.Workplane:
        """Retourne l'insert USB-A provisoire."""

        return self.build_usb()
