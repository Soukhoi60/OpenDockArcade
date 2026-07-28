"""
OpenDock Arcade
Parametric modular lower chassis V2.7
"""

from __future__ import annotations

import cadquery as cq

from config import cabinet, laptop
from core.frame import Frame
from core.placement import (
    chassis_installation_angle,
    chassis_installation_depth,
    chassis_installation_z,
)


class Chassis:
    """Châssis modulaire V2.7 incliné sous le Control Panel."""

    VERSION = "2.7"

    def __init__(self) -> None:
        self.pad_positions: list[tuple[float, float]] = []

    def installation_z(self) -> float:
        """
        Retourne la translation verticale du châssis dans la borne.

        La cote conserve le dégagement configuré entre le dessus du
        portable et les renforts intérieurs du Control Panel.
        """

        return chassis_installation_z()

    def installation_depth(self) -> float:
        """Retourne la translation du chassis depuis l'avant."""

        return chassis_installation_depth()

    def installation_angle(self) -> float:
        """Retourne l'inclinaison du chassis dans la borne."""

        return chassis_installation_angle()

    def _laptop_edges(
        self,
    ) -> tuple[float, float, float, float]:
        """Calcule les limites du portable dans le châssis."""

        chassis_front = -cabinet.base_depth / 2.0

        laptop_front = (
            chassis_front
            + cabinet.laptop_offset_front
        )

        laptop_rear = laptop_front + laptop.depth

        laptop_left = -laptop.width / 2.0
        laptop_right = laptop.width / 2.0

        return (
            laptop_left,
            laptop_right,
            laptop_front,
            laptop_rear,
        )

    def _calculate_support_positions(
        self,
    ) -> tuple[list[float], list[float]]:
        """Calcule les positions des six patins TPU."""

        (
            laptop_left,
            laptop_right,
            laptop_front,
            laptop_rear,
        ) = self._laptop_edges()

        pad_x = [
            laptop_left + cabinet.pad_offset_side,
            laptop_right - cabinet.pad_offset_side,
        ]

        pad_y = [
            laptop_front
            + cabinet.pad_offset_front_rear,

            (
                laptop_front
                + laptop_rear
            ) / 2.0,

            laptop_rear
            - cabinet.pad_offset_front_rear,
        ]

        return pad_x, pad_y

    def _add_crossbars(
        self,
        frame: Frame,
        crossbar_y: list[float],
    ) -> None:
        """
        Ajoute les trois traverses principales.

        Chaque traverse constitue la semelle supérieure d'une poutre
        renforcée par deux âmes inférieures.
        """

        crossbar_length = (
            cabinet.base_width
            - 2.0 * cabinet.rail_width
        )

        for y in crossbar_y:
            frame.add_box(
                x=0,
                y=y,
                z=0,
                width=crossbar_length,
                depth=cabinet.crossbar_width,
                height=cabinet.base_thickness,
            )

    def _add_reinforcement_ribs(
        self,
        frame: Frame,
        crossbar_y: list[float],
    ) -> None:
        """
        Ajoute deux âmes sous chaque traverse.

        Les deux nervures remplacent l'unique nervure centrale et
        améliorent la rigidité en flexion ainsi que la résistance
        à la torsion.
        """

        rib_length = (
            cabinet.base_width
            - 2.0 * cabinet.rail_width
            - 2.0 * cabinet.rib_end_margin
        )

        maximum_offset = (
            cabinet.crossbar_width / 2.0
            - cabinet.rib_width / 2.0
            - 1.0
        )

        rib_offset = min(
            cabinet.crossbar_width * 0.25,
            maximum_offset,
        )

        if rib_offset <= 0.0:
            raise ValueError(
                "La traverse est trop étroite pour recevoir "
                "deux nervures de renfort."
            )

        rib_z = (
            -cabinet.rib_height
            + 0.2
        )

        for y in crossbar_y:
            for offset_y in (
                -rib_offset,
                rib_offset,
            ):
                frame.add_box(
                    x=0,
                    y=y + offset_y,
                    z=rib_z,
                    width=rib_length,
                    depth=cabinet.rib_width,
                    height=cabinet.rib_height,
                )

    def _cut_pad_pockets(
        self,
        frame: Frame,
        pad_x: list[float],
        pad_y: list[float],
    ) -> None:
        """Découpe les six logements des patins TPU."""

        self.pad_positions = []

        pocket_z = (
            cabinet.base_thickness
            - cabinet.pad_pocket_depth
        )

        for x in pad_x:
            for y in pad_y:
                frame.cut_cylinder(
                    x=x,
                    y=y,
                    z=pocket_z,
                    diameter=cabinet.pad_diameter,
                    depth=(
                        cabinet.pad_pocket_depth
                        + 0.2
                    ),
                )

                self.pad_positions.append((x, y))

    def _joiner_boss_positions(
        self,
    ) -> list[tuple[float, float]]:
        """
        Retourne les huit emplacements des inserts.

        Deux plaques relient gauche/droite.
        Deux plaques relient avant/arrière.
        """

        half_spacing = (
            cabinet.joiner_hole_spacing / 2.0
        )

        positions: list[tuple[float, float]] = []

        # Plaque avant gauche/droite.
        positions.extend([
            (
                -half_spacing,
                cabinet.joiner_front_y,
            ),
            (
                half_spacing,
                cabinet.joiner_front_y,
            ),
        ])

        # Plaque arrière gauche/droite.
        positions.extend([
            (
                -half_spacing,
                cabinet.joiner_rear_y,
            ),
            (
                half_spacing,
                cabinet.joiner_rear_y,
            ),
        ])

        # Plaque gauche avant/arrière.
        positions.extend([
            (
                -cabinet.joiner_side_x,
                -half_spacing,
            ),
            (
                -cabinet.joiner_side_x,
                half_spacing,
            ),
        ])

        # Plaque droite avant/arrière.
        positions.extend([
            (
                cabinet.joiner_side_x,
                -half_spacing,
            ),
            (
                cabinet.joiner_side_x,
                half_spacing,
            ),
        ])

        return positions

    def _add_radial_boss_ribs(
        self,
        frame: Frame,
        positions: list[tuple[float, float]],
        *,
        boss_diameter: float,
        boss_height: float,
    ) -> None:
        """
        Ajoute quatre nervures radiales autour de chaque bossage.

        Les dimensions sont dérivées du diamètre du bossage afin de ne
        nécessiter aucun nouveau paramètre dans la configuration.
        """

        rib_width = max(2.4, boss_diameter * 0.22)
        rib_length = max(4.0, boss_diameter * 0.45)
        rib_height = max(2.0, boss_height * 0.65)

        rib_z = (
            -rib_height
            + 0.2
        )

        radial_offset = (
            boss_diameter / 2.0
            + rib_length / 2.0
            - 0.6
        )

        half_width = cabinet.base_width / 2.0
        half_depth = cabinet.base_depth / 2.0

        def add_rib_if_inside(
            *,
            x: float,
            y: float,
            width: float,
            depth: float,
        ) -> None:
            """Ajoute une nervure contenue dans l'enveloppe du châssis."""

            if (
                x - width / 2.0 < -half_width
                or x + width / 2.0 > half_width
                or y - depth / 2.0 < -half_depth
                or y + depth / 2.0 > half_depth
            ):
                return

            frame.add_box(
                x=x,
                y=y,
                z=rib_z,
                width=width,
                depth=depth,
                height=rib_height,
            )

        for x, y in positions:
            add_rib_if_inside(
                x=x - radial_offset,
                y=y,
                width=rib_length,
                depth=rib_width,
            )
            add_rib_if_inside(
                x=x + radial_offset,
                y=y,
                width=rib_length,
                depth=rib_width,
            )
            add_rib_if_inside(
                x=x,
                y=y - radial_offset,
                width=rib_width,
                depth=rib_length,
            )
            add_rib_if_inside(
                x=x,
                y=y + radial_offset,
                width=rib_width,
                depth=rib_length,
            )

    def _add_joiner_bosses(
        self,
        frame: Frame,
    ) -> None:
        """Ajoute les huit bossages sous le châssis."""

        boss_z = (
            -cabinet.joiner_boss_height
            + 0.2
        )

        for x, y in self._joiner_boss_positions():
            frame.add_cylinder(
                x=x,
                y=y,
                z=boss_z,
                diameter=cabinet.joiner_boss_diameter,
                height=cabinet.joiner_boss_height,
            )

    def _cut_joiner_insert_pockets(
        self,
        frame: Frame,
    ) -> None:
        """
        Découpe les logements des inserts thermiques.

        Les logements sont ouverts depuis le dessous.
        """

        pocket_z = (
            -cabinet.joiner_boss_height
            - 0.2
        )

        for x, y in self._joiner_boss_positions():
            frame.cut_cylinder(
                x=x,
                y=y,
                z=pocket_z,
                diameter=cabinet.joiner_insert_diameter,
                depth=(
                    cabinet.joiner_insert_depth
                    + 0.4
                ),
            )

    def _guide_mount_positions(
        self,
    ) -> list[tuple[float, float]]:
        """Retourne les quatre positions des guides latéraux."""

        return [
            (
                -cabinet.guide_mount_x,
                cabinet.guide_front_y,
            ),
            (
                -cabinet.guide_mount_x,
                cabinet.guide_rear_y,
            ),
            (
                cabinet.guide_mount_x,
                cabinet.guide_front_y,
            ),
            (
                cabinet.guide_mount_x,
                cabinet.guide_rear_y,
            ),
        ]

    def _add_guide_mount_bosses(
        self,
        frame: Frame,
    ) -> None:
        """Ajoute les bossages de fixation des guides."""

        boss_z = (
            -cabinet.guide_boss_height
            + 0.2
        )

        for x, y in self._guide_mount_positions():
            frame.add_cylinder(
                x=x,
                y=y,
                z=boss_z,
                diameter=cabinet.guide_boss_diameter,
                height=cabinet.guide_boss_height,
            )

    def _cut_guide_insert_pockets(
        self,
        frame: Frame,
    ) -> None:
        """Découpe les logements des inserts M3 des guides."""

        pocket_z = (
            -cabinet.guide_boss_height
            - 0.2
        )

        for x, y in self._guide_mount_positions():
            frame.cut_cylinder(
                x=x,
                y=y,
                z=pocket_z,
                diameter=cabinet.guide_insert_diameter,
                depth=(
                    cabinet.guide_insert_depth
                    + 0.4
                ),
            )

    def _rear_stop_mount_positions(
        self,
    ) -> list[tuple[float, float]]:
        """Retourne les deux positions des butées arrière."""

        return [
            (
                -cabinet.rear_stop_mount_x,
                cabinet.rear_stop_mount_y,
            ),
            (
                cabinet.rear_stop_mount_x,
                cabinet.rear_stop_mount_y,
            ),
        ]

    def _front_stop_mount_positions(
        self,
    ) -> list[tuple[float, float]]:
        """Retourne les deux positions des butees avant."""

        return [
            (
                -cabinet.front_stop_mount_x,
                cabinet.front_stop_mount_y,
            ),
            (
                cabinet.front_stop_mount_x,
                cabinet.front_stop_mount_y,
            ),
        ]

    def _add_rear_stop_mount_bosses(
        self,
        frame: Frame,
    ) -> None:
        """Ajoute les bossages de fixation des butées arrière."""

        boss_z = (
            -cabinet.rear_stop_boss_height
            + 0.2
        )

        for x, y in self._rear_stop_mount_positions():
            frame.add_cylinder(
                x=x,
                y=y,
                z=boss_z,
                diameter=cabinet.rear_stop_boss_diameter,
                height=cabinet.rear_stop_boss_height,
            )

    def _cut_rear_stop_insert_pockets(
        self,
        frame: Frame,
    ) -> None:
        """Découpe les logements des inserts M3 des butées."""

        pocket_z = (
            -cabinet.rear_stop_boss_height
            - 0.2
        )

        for x, y in self._rear_stop_mount_positions():
            frame.cut_cylinder(
                x=x,
                y=y,
                z=pocket_z,
                diameter=cabinet.rear_stop_insert_diameter,
                depth=(
                    cabinet.rear_stop_insert_depth
                    + 0.4
                ),
            )

    def _add_front_stop_mount_bosses(
        self,
        frame: Frame,
    ) -> None:
        """Ajoute les bossages de fixation des butees avant."""

        boss_z = (
            -cabinet.rear_stop_boss_height
            + 0.2
        )

        for x, y in self._front_stop_mount_positions():
            frame.add_cylinder(
                x=x,
                y=y,
                z=boss_z,
                diameter=cabinet.rear_stop_boss_diameter,
                height=cabinet.rear_stop_boss_height,
            )

    def _cut_front_stop_insert_pockets(
        self,
        frame: Frame,
    ) -> None:
        """Decoupe les logements des inserts M3 des butees avant."""

        pocket_z = (
            -cabinet.rear_stop_boss_height
            - 0.2
        )

        for x, y in self._front_stop_mount_positions():
            frame.cut_cylinder(
                x=x,
                y=y,
                z=pocket_z,
                diameter=cabinet.rear_stop_insert_diameter,
                depth=(
                    cabinet.rear_stop_insert_depth
                    + 0.4
                ),
            )

    def _cable_clip_mount_positions(
        self,
    ) -> list[tuple[float, float]]:
        """Retourne les deux positions des clips de câbles."""

        return [
            (
                -cabinet.cable_clip_mount_x,
                cabinet.cable_clip_mount_y,
            ),
            (
                cabinet.cable_clip_mount_x,
                cabinet.cable_clip_mount_y,
            ),
        ]

    def _add_cable_clip_mount_bosses(
        self,
        frame: Frame,
    ) -> None:
        """Ajoute les bossages de fixation des clips."""

        boss_z = (
            -cabinet.cable_clip_boss_height
            + 0.2
        )

        for x, y in self._cable_clip_mount_positions():
            frame.add_cylinder(
                x=x,
                y=y,
                z=boss_z,
                diameter=cabinet.cable_clip_boss_diameter,
                height=cabinet.cable_clip_boss_height,
            )

    def _cut_cable_clip_insert_pockets(
        self,
        frame: Frame,
    ) -> None:
        """Découpe les logements des inserts M3 des clips."""

        pocket_z = (
            -cabinet.cable_clip_boss_height
            - 0.2
        )

        for x, y in self._cable_clip_mount_positions():
            frame.cut_cylinder(
                x=x,
                y=y,
                z=pocket_z,
                diameter=cabinet.cable_clip_insert_diameter,
                depth=(
                    cabinet.cable_clip_insert_depth
                    + 0.4
                ),
            )

    def _screen_support_mount_positions(
        self,
    ) -> list[tuple[float, float]]:
        """Retourne les positions des deux supports d’écran."""

        return [
            (
                -cabinet.screen_support_mount_x,
                cabinet.screen_support_mount_y,
            ),
            (
                cabinet.screen_support_mount_x,
                cabinet.screen_support_mount_y,
            ),
        ]

    def _add_screen_support_bridges(
        self,
        frame: Frame,
    ) -> None:
        """
        Relie les bossages des supports d'écran au rail arrière.

        Sans ces ponts, chaque bossage arrière peut devenir un solide
        indépendant après la découpe du châssis en quatre modules.
        """

        rear_edge_y = cabinet.base_depth / 2.0
        bridge_depth = (
            rear_edge_y
            - cabinet.screen_support_mount_y
        )

        if bridge_depth <= 0.0:
            raise ValueError(
                "La position des supports d'écran doit rester "
                "à l'intérieur du bord arrière du châssis."
            )

        bridge_center_y = (
            cabinet.screen_support_mount_y
            + rear_edge_y
        ) / 2.0

        bridge_z = (
            -cabinet.screen_support_boss_height
            + 0.2
        )

        for x in (
            -cabinet.screen_support_mount_x,
            cabinet.screen_support_mount_x,
        ):
            frame.add_box(
                x=x,
                y=bridge_center_y,
                z=bridge_z,
                width=cabinet.screen_support_boss_diameter,
                depth=bridge_depth,
                height=cabinet.screen_support_boss_height,
            )

    def _add_screen_support_mount_bosses(
        self,
        frame: Frame,
    ) -> None:
        """Ajoute les bossages des supports d’écran."""

        boss_z = (
            -cabinet.screen_support_boss_height
            + 0.2
        )

        for x, y in self._screen_support_mount_positions():
            frame.add_cylinder(
                x=x,
                y=y,
                z=boss_z,
                diameter=(
                    cabinet.screen_support_boss_diameter
                ),
                height=(
                    cabinet.screen_support_boss_height
                ),
            )

    def _cut_screen_support_insert_pockets(
        self,
        frame: Frame,
    ) -> None:
        """Découpe les logements d’inserts des supports."""

        pocket_z = (
            -cabinet.screen_support_boss_height
            - 0.2
        )

        for x, y in self._screen_support_mount_positions():
            frame.cut_cylinder(
                x=x,
                y=y,
                z=pocket_z,
                diameter=(
                    cabinet.screen_support_insert_diameter
                ),
                depth=(
                    cabinet.screen_support_insert_depth
                    + 0.4
                ),
            )


    def _add_longitudinal_beams(
        self,
        frame: Frame,
        crossbar_y: list[float],
    ) -> None:
        """
        Ajoute deux longerons porteurs en T inversé.

        La semelle inférieure éloigne la matière de l'axe neutre et
        stabilise l'âme. La section reste plus légère que l'ancienne
        nervure rectangulaire tout en reliant les trois traverses.
        """

        if len(crossbar_y) < 3:
            return

        length = crossbar_y[-1] - crossbar_y[0]
        center_y = (
            crossbar_y[0]
            + crossbar_y[-1]
        ) / 2.0
        x_offset = cabinet.base_width * 0.18

        web_width = max(
            3.2,
            cabinet.rib_width * 0.5,
        )
        flange_width = max(
            16.0,
            cabinet.rib_width * 2.5,
        )
        flange_thickness = max(
            2.4,
            cabinet.rib_width * 0.4,
        )

        web_z = -cabinet.rib_height + 0.2
        flange_z = web_z

        for x in (-x_offset, x_offset):
            frame.add_box(
                x=x,
                y=center_y,
                z=web_z,
                width=web_width,
                depth=length,
                height=cabinet.rib_height,
            )

            frame.add_box(
                x=x,
                y=center_y,
                z=flange_z,
                width=flange_width,
                depth=length,
                height=flange_thickness,
            )

    def _side_mount_positions(
        self,
    ) -> list[tuple[float, float]]:
        """Retourne les quatre fixations du châssis aux flancs."""

        return [
            (side, y)
            for side in (-1.0, 1.0)
            for y in (
                -cabinet.chassis_side_mount_y,
                cabinet.chassis_side_mount_y,
            )
        ]

    def _add_side_mount_bosses(
        self,
        frame: Frame,
    ) -> None:
        """Ajoute les blocs d'inserts contre les faces des flancs."""

        boss_depth = (
            cabinet.chassis_side_mount_boss_depth
        )
        boss_height = (
            cabinet.chassis_side_mount_boss_height
        )

        for side, y in self._side_mount_positions():
            frame.add_box(
                x=side * (
                    cabinet.base_width / 2.0
                    - boss_depth / 2.0
                ),
                y=y,
                z=(
                    cabinet.base_thickness
                    - boss_height
                ),
                width=boss_depth,
                depth=(
                    cabinet.chassis_side_mount_boss_width
                ),
                height=boss_height,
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

        width = cabinet.base_width
        height = cabinet.chassis_side_mount_boss_height

        for side, y in self._side_mount_positions():
            cutter = self._make_x_cylinder(
                start_x=side * (
                    width / 2.0 + 0.2
                ),
                y=y,
                z=(
                    cabinet.base_thickness
                    - height / 2.0
                ),
                diameter=(
                    cabinet.chassis_side_mount_insert_diameter
                ),
                length=(
                    cabinet.chassis_side_mount_insert_depth
                    + 0.4
                ),
                direction_x=-side,
            )

            frame.cut_solid(cutter)

    def build_full(self) -> cq.Workplane:
        """Construit le châssis complet avant découpage."""

        frame = (
            Frame()
            .create_base(
                cabinet.base_width,
                cabinet.base_depth,
                cabinet.base_thickness,
            )
            .hollow(
                cabinet.rail_width
            )
        )

        pad_x, crossbar_y = (
            self._calculate_support_positions()
        )

        self._add_crossbars(
            frame,
            crossbar_y,
        )

        self._add_reinforcement_ribs(
            frame,
            crossbar_y,
        )

        self._add_longitudinal_beams(
            frame,
            crossbar_y,
        )

        self._add_side_mount_bosses(frame)
        self._cut_side_mount_insert_pockets(frame)

        self._cut_pad_pockets(
            frame,
            pad_x,
            crossbar_y,
        )

        self._add_joiner_bosses(frame)
        self._add_radial_boss_ribs(
            frame,
            self._joiner_boss_positions(),
            boss_diameter=cabinet.joiner_boss_diameter,
            boss_height=cabinet.joiner_boss_height,
        )
        self._cut_joiner_insert_pockets(frame)

        self._add_guide_mount_bosses(frame)
        self._add_radial_boss_ribs(
            frame,
            self._guide_mount_positions(),
            boss_diameter=cabinet.guide_boss_diameter,
            boss_height=cabinet.guide_boss_height,
        )
        self._cut_guide_insert_pockets(frame)

        self._add_rear_stop_mount_bosses(frame)
        self._add_radial_boss_ribs(
            frame,
            self._rear_stop_mount_positions(),
            boss_diameter=cabinet.rear_stop_boss_diameter,
            boss_height=cabinet.rear_stop_boss_height,
        )
        self._cut_rear_stop_insert_pockets(frame)

        self._add_front_stop_mount_bosses(frame)
        self._add_radial_boss_ribs(
            frame,
            self._front_stop_mount_positions(),
            boss_diameter=cabinet.rear_stop_boss_diameter,
            boss_height=cabinet.rear_stop_boss_height,
        )
        self._cut_front_stop_insert_pockets(frame)

        self._add_cable_clip_mount_bosses(frame)
        self._add_radial_boss_ribs(
            frame,
            self._cable_clip_mount_positions(),
            boss_diameter=cabinet.cable_clip_boss_diameter,
            boss_height=cabinet.cable_clip_boss_height,
        )
        self._cut_cable_clip_insert_pockets(frame)

        self._add_screen_support_bridges(frame)
        self._add_screen_support_mount_bosses(frame)
        self._add_radial_boss_ribs(
            frame,
            self._screen_support_mount_positions(),
            boss_diameter=cabinet.screen_support_boss_diameter,
            boss_height=cabinet.screen_support_boss_height,
        )
        self._cut_screen_support_insert_pockets(frame)

        return frame.clean().build()

    def _cutting_box(
        self,
        *,
        center_x: float,
        center_y: float,
        width: float,
        depth: float,
    ) -> cq.Workplane:
        """Crée un volume servant à extraire un module."""

        total_height = (
            cabinet.base_thickness
            + cabinet.rib_height
            + cabinet.joiner_boss_height
            + 30.0
        )

        return (
            cq.Workplane("XY")
            .box(
                width,
                depth,
                total_height,
                centered=(True, True, True),
            )
            .translate(
                (
                    center_x,
                    center_y,
                    -cabinet.rib_height / 2.0,
                )
            )
        )

    def build_modules(
        self,
    ) -> dict[str, cq.Workplane]:
        """Découpe le châssis en quatre modules imprimables."""

        full_model = self.build_full()

        half_width = cabinet.base_width / 2.0
        half_depth = cabinet.base_depth / 2.0
        half_gap = cabinet.split_gap / 2.0

        module_width = half_width - half_gap
        module_depth = half_depth - half_gap

        left_center_x = (
            -cabinet.base_width / 4.0
            - half_gap / 2.0
        )

        right_center_x = (
            cabinet.base_width / 4.0
            + half_gap / 2.0
        )

        front_center_y = (
            -cabinet.base_depth / 4.0
            - half_gap / 2.0
        )

        rear_center_y = (
            cabinet.base_depth / 4.0
            + half_gap / 2.0
        )

        cutting_boxes = {
            "front_left": self._cutting_box(
                center_x=left_center_x,
                center_y=front_center_y,
                width=module_width,
                depth=module_depth,
            ),
            "front_right": self._cutting_box(
                center_x=right_center_x,
                center_y=front_center_y,
                width=module_width,
                depth=module_depth,
            ),
            "rear_left": self._cutting_box(
                center_x=left_center_x,
                center_y=rear_center_y,
                width=module_width,
                depth=module_depth,
            ),
            "rear_right": self._cutting_box(
                center_x=right_center_x,
                center_y=rear_center_y,
                width=module_width,
                depth=module_depth,
            ),
        }

        modules: dict[str, cq.Workplane] = {}

        for name, cutting_box in cutting_boxes.items():
            modules[name] = (
                full_model
                .intersect(cutting_box)
                .clean()
            )

        return modules

    def build(self) -> cq.Workplane:
        """Retourne le châssis complet."""

        return self.build_full()
