"""
OpenDock Arcade
Shared assembly placement calculations
"""

from __future__ import annotations

import math

from config import cabinet, laptop


def control_panel_length() -> float:
    """Retourne la longueur reelle du Control Panel incline."""

    angle = math.radians(
        cabinet.side_panel_control_angle
    )

    return (
        cabinet.side_panel_control_depth
        / math.cos(angle)
    )


def chassis_installation_angle() -> float:
    """Retourne l'inclinaison du chassis dans la borne."""

    return cabinet.chassis_installation_angle


def control_panel_structure_depth() -> float:
    """Retourne la profondeur interieure maximale du Control Panel."""

    return max(
        cabinet.control_panel_structure_height,
        cabinet.control_panel_joiner_boss_height,
        cabinet.control_panel_mount_boss_height,
    )


def laptop_top_from_chassis_origin() -> float:
    """Retourne la cote locale du dessus du portable."""

    pad_projection = max(
        0.0,
        cabinet.pad_height
        - cabinet.pad_pocket_depth,
    )

    return (
        cabinet.base_thickness
        + pad_projection
        + laptop.height
    )


def chassis_installation_depth() -> float:
    """
    Retourne la translation du centre du chassis depuis l'avant.

    Le bord avant de la face superieure du chassis reste aligne
    avec le bord avant du Control Panel.
    """

    angle = math.radians(
        chassis_installation_angle()
    )

    return (
        cabinet.base_depth / 2.0
        * math.cos(angle)
        + cabinet.base_thickness
        * math.sin(angle)
    )


def chassis_installation_z() -> float:
    """
    Retourne la translation verticale du chassis dans la borne.

    Le chassis est parallele au Control Panel. Le dessus du portable
    conserve le degagement configure sous la partie interieure la
    plus profonde du panneau.
    """

    if abs(
        chassis_installation_angle()
        - cabinet.side_panel_control_angle
    ) > 0.01:
        raise ValueError(
            "Le chassis V2.7 doit rester parallele au Control Panel."
        )

    angle = math.radians(
        chassis_installation_angle()
    )

    control_visible_plane = (
        cabinet.side_panel_control_front_height
        * math.cos(angle)
    )

    laptop_target_plane = (
        control_visible_plane
        - control_panel_structure_depth()
        - cabinet.laptop_control_panel_clearance
    )

    return (
        laptop_target_plane
        - laptop_top_from_chassis_origin()
        + chassis_installation_depth()
        * math.sin(angle)
    ) / math.cos(angle)


def chassis_to_side_profile(
    local_y: float,
    local_z: float,
) -> tuple[float, float]:
    """
    Transforme un point local du chassis en profondeur/hauteur.

    La rotation est effectuee autour de l'axe transversal X.
    """

    angle = math.radians(
        chassis_installation_angle()
    )

    return (
        chassis_installation_depth()
        + local_y * math.cos(angle)
        - local_z * math.sin(angle),
        chassis_installation_z()
        + local_y * math.sin(angle)
        + local_z * math.cos(angle),
    )


def laptop_control_panel_clearance() -> float:
    """Calcule le degagement normal reel sous le Control Panel."""

    angle = math.radians(
        chassis_installation_angle()
    )

    control_underface_plane = (
        cabinet.side_panel_control_front_height
        * math.cos(angle)
        - control_panel_structure_depth()
    )

    laptop_top_plane = (
        chassis_installation_z()
        * math.cos(angle)
        - chassis_installation_depth()
        * math.sin(angle)
        + laptop_top_from_chassis_origin()
    )

    return control_underface_plane - laptop_top_plane


def laptop_screen_hinge_position() -> tuple[float, float]:
    """Retourne la profondeur et la hauteur de la charniere d'ecran."""

    laptop_front = (
        -cabinet.base_depth / 2.0
        + cabinet.laptop_offset_front
    )
    hinge_y = laptop_front + laptop.depth

    return chassis_to_side_profile(
        hinge_y,
        laptop_top_from_chassis_origin(),
    )


def bezel_visible_center() -> tuple[float, float]:
    """Retourne le centre profondeur/hauteur de la face du bezel."""

    screen_angle = math.radians(
        cabinet.side_panel_screen_angle
    )
    hinge_depth, hinge_height = (
        laptop_screen_hinge_position()
    )

    screen_global_tilt = (
        cabinet.screen_support_tilt_angle
        - chassis_installation_angle()
    )
    expected_tilt = (
        90.0
        - cabinet.side_panel_screen_angle
    )

    if abs(screen_global_tilt - expected_tilt) > 0.01:
        raise ValueError(
            "L'ecran doit rester parallele au bezel et a la zone ecran."
        )

    screen_center_distance = (
        laptop.bezel_height / 2.0
    )
    visible_front_offset = (
        laptop.screen_thickness / 2.0
        + cabinet.bezel_screen_clearance
        + cabinet.bezel_panel_depth
    )

    return (
        hinge_depth
        + screen_center_distance * math.cos(screen_angle)
        - visible_front_offset * math.sin(screen_angle),
        hinge_height
        + screen_center_distance * math.sin(screen_angle)
        + visible_front_offset * math.cos(screen_angle),
    )


def bezel_side_mount_positions(
) -> list[tuple[float, float]]:
    """Retourne les deux fixations du bezel dans chaque flanc."""

    screen_angle = math.radians(
        cabinet.side_panel_screen_angle
    )
    center_depth, center_height = bezel_visible_center()
    boss_center_depth = (
        cabinet.bezel_side_mount_boss_depth / 2.0
    )

    positions: list[tuple[float, float]] = []

    for offset in (
        -cabinet.bezel_side_mount_offset,
        cabinet.bezel_side_mount_offset,
    ):
        positions.append(
            (
                center_depth
                + offset * math.cos(screen_angle)
                + boss_center_depth * math.sin(screen_angle),
                center_height
                + offset * math.sin(screen_angle)
                - boss_center_depth * math.cos(screen_angle),
            )
        )

    return positions


def chassis_side_mount_positions(
) -> list[tuple[float, float]]:
    """
    Retourne les positions profondeur/hauteur dans un flanc.

    Chaque tuple contient :

        (profondeur depuis l'avant, hauteur)
    """

    mount_z = (
        cabinet.base_thickness
        - cabinet.chassis_side_mount_boss_height / 2.0
    )

    return [
        chassis_to_side_profile(y, mount_z)
        for y in (
            -cabinet.chassis_side_mount_y,
            cabinet.chassis_side_mount_y,
        )
    ]


def front_io_side_mount_positions(
) -> list[tuple[float, float]]:
    """
    Retourne la fixation profondeur/hauteur de la facade I/O.

    Un point identique est utilise dans chaque flanc.
    """

    return [
        (
            cabinet.front_io_panel_front_depth
            + cabinet.front_io_panel_structure_depth / 2.0,
            cabinet.front_io_panel_bottom_height
            + cabinet.front_io_panel_height / 2.0,
        )
    ]


def control_panel_side_mount_positions(
) -> list[tuple[float, float]]:
    """
    Retourne les positions profondeur/hauteur dans un flanc.

    Les centres suivent la pente du Control Panel et sont decales
    vers l'interieur de la moitie de la hauteur des bossages.
    """

    angle = math.radians(
        cabinet.side_panel_control_angle
    )
    length = control_panel_length()
    normal_offset = (
        cabinet.control_panel_mount_boss_height
        / 2.0
    )

    positions: list[tuple[float, float]] = []

    for distance in (
        cabinet.control_panel_mount_offset,
        length - cabinet.control_panel_mount_offset,
    ):
        positions.append(
            (
                distance * math.cos(angle)
                + normal_offset * math.sin(angle),
                cabinet.side_panel_control_front_height
                + distance * math.sin(angle)
                - normal_offset * math.cos(angle),
            )
        )

    return positions
