"""
OpenDock Arcade
Reinforced universal side panel section joiner
"""

from __future__ import annotations

import cadquery as cq

from config import cabinet


class SidePanelJoiner:
    """
    Plaque universelle renforcée pour l’assemblage des sections de flanc.

    La pièce conserve les interfaces de la première version :

    - même encombrement maximal ;
    - même entraxe des deux inserts thermiques M3 ;
    - même épaisseur ;
    - même face supérieure placée contre le flanc.

    Sa forme en os concentre la matière autour des inserts et sur l’axe
    qui relie les deux vis.
    """

    _MIN_WEB_WIDTH = 8.0
    _MIN_BOSS_DIAMETER = 14.0

    _ENTRY_EXTRA_DIAMETER = 0.8
    _ENTRY_DEPTH = 0.8

    _BOOLEAN_MARGIN = 0.2

    def _validate_parameters(self) -> None:
        """Vérifie que la géométrie peut être construite."""

        length = cabinet.side_panel_joiner_length
        width = cabinet.side_panel_joiner_width
        thickness = cabinet.side_panel_joiner_thickness

        offset = cabinet.side_panel_joiner_hole_offset

        insert_diameter = (
            cabinet.side_panel_joiner_insert_diameter
        )
        insert_depth = (
            cabinet.side_panel_joiner_insert_depth
        )

        corner_radius = (
            cabinet.side_panel_joiner_corner_radius
        )

        if length <= 0.0:
            raise ValueError(
                "side_panel_joiner_length doit être "
                "supérieur à zéro."
            )

        if width <= 0.0:
            raise ValueError(
                "side_panel_joiner_width doit être "
                "supérieur à zéro."
            )

        if thickness <= 0.0:
            raise ValueError(
                "side_panel_joiner_thickness doit être "
                "supérieur à zéro."
            )

        if offset <= 0.0:
            raise ValueError(
                "side_panel_joiner_hole_offset doit être "
                "supérieur à zéro."
            )

        if insert_diameter <= 0.0:
            raise ValueError(
                "side_panel_joiner_insert_diameter doit être "
                "supérieur à zéro."
            )

        if not 0.0 < insert_depth < thickness:
            raise ValueError(
                "side_panel_joiner_insert_depth doit être "
                "compris entre zéro et l’épaisseur de la plaque."
            )

        if corner_radius < 0.0:
            raise ValueError(
                "side_panel_joiner_corner_radius ne peut pas "
                "être négatif."
            )

        if 2.0 * offset >= length:
            raise ValueError(
                "L’entraxe des inserts dépasse la longueur "
                "disponible."
            )

        if insert_diameter + 4.0 > width:
            raise ValueError(
                "La largeur de la plaque est insuffisante "
                "autour des inserts."
            )

    def _insert_positions(
        self,
    ) -> list[tuple[float, float]]:
        """Retourne les positions des deux inserts."""

        offset = (
            cabinet.side_panel_joiner_hole_offset
        )

        return [
            (-offset, 0.0),
            (offset, 0.0),
        ]

    def _boss_diameter(self) -> float:
        """
        Calcule le diamètre extérieur des renforts d’inserts.

        Une paroi radiale importante est conservée autour des
        logements, dans la limite de la largeur configurée.
        """

        required_diameter = (
            cabinet.side_panel_joiner_insert_diameter
            + 8.0
        )

        return min(
            cabinet.side_panel_joiner_width,
            max(
                self._MIN_BOSS_DIAMETER,
                required_diameter,
            ),
        )

    def _web_width(self) -> float:
        """Calcule la largeur de l’âme longitudinale."""

        return min(
            self._boss_diameter() - 2.0,
            max(
                self._MIN_WEB_WIDTH,
                (
                    cabinet.side_panel_joiner_width
                    * 0.45
                ),
            ),
        )

    def _build_raw_body(self) -> cq.Workplane:
        """
        Construit le corps renforcé en forme d’os.

        Il comprend :

        - deux bossages autour des inserts ;
        - une âme centrale entre les deux vis ;
        - deux prolongements vers les extrémités.
        """

        length = (
            cabinet.side_panel_joiner_length
        )
        thickness = (
            cabinet.side_panel_joiner_thickness
        )
        offset = (
            cabinet.side_panel_joiner_hole_offset
        )

        boss_diameter = self._boss_diameter()
        web_width = self._web_width()

        body = (
            cq.Workplane("XY")
            .box(
                2.0 * offset,
                web_width,
                thickness,
                centered=(
                    True,
                    True,
                    False,
                ),
            )
        )

        end_extension = max(
            0.0,
            length / 2.0 - offset,
        )

        for x, _ in self._insert_positions():
            boss = (
                cq.Workplane("XY")
                .center(
                    x,
                    0.0,
                )
                .circle(
                    boss_diameter / 2.0
                )
                .extrude(
                    thickness
                )
            )

            body = body.union(
                boss
            )

            if end_extension <= 0.0:
                continue

            direction = (
                -1.0
                if x < 0.0
                else 1.0
            )

            extension_center_x = (
                x
                + direction
                * end_extension
                / 2.0
            )

            extension = (
                cq.Workplane("XY")
                .box(
                    end_extension,
                    web_width,
                    thickness,
                    centered=(
                        True,
                        True,
                        False,
                    ),
                )
                .translate(
                    (
                        extension_center_x,
                        0.0,
                        0.0,
                    )
                )
            )

            body = body.union(
                extension
            )

        return body.clean()

    def _apply_edge_fillets(
        self,
        body: cq.Workplane,
    ) -> cq.Workplane:
        """Arrondit les arêtes verticales extérieures."""

        requested_radius = (
            cabinet.side_panel_joiner_corner_radius
        )

        if requested_radius <= 0.0:
            return body

        maximum_radius = min(
            requested_radius,
            self._web_width() / 2.0 - 0.2,
            (
                cabinet.side_panel_joiner_thickness
                / 2.0
                - 0.2
            ),
        )

        if maximum_radius <= 0.0:
            return body

        try:
            return (
                body
                .edges("|Z")
                .fillet(
                    maximum_radius
                )
            )

        except Exception:
            print(
                "Avertissement : impossible d’appliquer "
                "les arrondis de la plaque de flanc renforcée."
            )

            return body

    def _make_insert_pocket(
        self,
        *,
        x: float,
        y: float,
    ) -> cq.Workplane:
        """
        Construit un logement d’insert avec entrée de guidage.

        Une courte entrée élargie facilite le positionnement de
        l’insert avant son installation au fer à souder.
        """

        thickness = (
            cabinet.side_panel_joiner_thickness
        )
        insert_diameter = (
            cabinet.side_panel_joiner_insert_diameter
        )
        insert_depth = (
            cabinet.side_panel_joiner_insert_depth
        )

        pocket_start_z = (
            thickness
            - insert_depth
            - self._BOOLEAN_MARGIN / 2.0
        )

        main_pocket = (
            cq.Workplane("XY")
            .circle(
                insert_diameter / 2.0
            )
            .extrude(
                insert_depth
                + self._BOOLEAN_MARGIN
            )
            .translate(
                (
                    x,
                    y,
                    pocket_start_z,
                )
            )
        )

        entry_depth = min(
            self._ENTRY_DEPTH,
            insert_depth * 0.25,
        )

        entry_start_z = (
            thickness
            - entry_depth
            - self._BOOLEAN_MARGIN / 2.0
        )

        entry_pocket = (
            cq.Workplane("XY")
            .circle(
                (
                    insert_diameter
                    + self._ENTRY_EXTRA_DIAMETER
                )
                / 2.0
            )
            .extrude(
                entry_depth
                + self._BOOLEAN_MARGIN
            )
            .translate(
                (
                    x,
                    y,
                    entry_start_z,
                )
            )
        )

        return main_pocket.union(
            entry_pocket
        )

    def _cut_insert_pockets(
        self,
        body: cq.Workplane,
    ) -> cq.Workplane:
        """
        Découpe les logements depuis la face supérieure.

        Cette face reste la face placée contre le flanc.
        """

        result = body

        for x, y in self._insert_positions():
            pocket = self._make_insert_pocket(
                x=x,
                y=y,
            )

            result = result.cut(
                pocket
            )

        return result

    def build(self) -> cq.Workplane:
        """Construit la plaque renforcée complète."""

        self._validate_parameters()

        body = self._build_raw_body()

        body = self._apply_edge_fillets(
            body
        )

        body = self._cut_insert_pockets(
            body
        )

        return body.clean()