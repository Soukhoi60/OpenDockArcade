"""
OpenDock Arcade Generator
"""

from __future__ import annotations

from pathlib import Path

from config import cabinet
from core.assembly import write_assembly_guide
from core.bom import BOMItem, write_bom
from core.export import export
from core.hardware import HardwareItem, write_hardware_list
from core.print_list import PrintItem, write_print_list

from parts.cable_clip import CableClip
from parts.bezel import Bezel, BezelJoiner
from parts.chassis import Chassis
from parts.control_panel import ControlPanel
from parts.front_io_panel import (
    FrontIOInsert,
    FrontIOPanel,
)
from parts.insert_test_coupon import InsertTestCoupon
from parts.joiner_plate import JoinerPlate
from parts.laptop_guide import LaptopGuide
from parts.laptop_rear_stop import (
    LaptopFrontStop,
    LaptopRearStop,
)
from parts.m3_screw_test_coupon import M3ScrewTestCoupon
from parts.screen_support import ScreenSupport
from parts.screen_support_pad import ScreenSupportPad
from parts.alignment_key import AlignmentKey
from parts.side_panel import SidePanel
from parts.side_panel_joiner import SidePanelJoiner
from parts.top_panel import TopPanel
from parts.tpu_pad import TPUPad


OUTPUT_DIRECTORY = Path("output")
DOCS_DIRECTORY = OUTPUT_DIRECTORY / "docs"


def validate_fastener_plan() -> None:
    """Vérifie les engagements de vis utilisés dans la documentation."""

    engagements = {
        "jonction standard M3×6": (
            cabinet.m3_screw_short_length
            - (
                cabinet.joiner_plate_thickness
                - cabinet.joiner_screw_head_depth
            )
        ),
        "insert USB-A M3×6": (
            cabinet.m3_screw_short_length
            - (
                cabinet.front_io_insert_thickness
                - cabinet.front_io_insert_screw_head_depth
            )
        ),
        "accessoire standard M3×8": (
            cabinet.m3_screw_accessory_length
            - (
                cabinet.guide_base_thickness
                - cabinet.guide_screw_head_depth
            )
        ),
        "support écran M3×8": (
            cabinet.m3_screw_accessory_length
            - (
                cabinet.screen_support_base_thickness
                - cabinet.screen_support_screw_head_depth
            )
        ),
        "fixation latérale M3×20": (
            cabinet.m3_screw_side_length
            - (
                cabinet.side_panel_thickness
                - cabinet.chassis_side_mount_screw_head_depth
            )
        ),
    }

    for usage, engagement in engagements.items():
        if not 3.8 <= engagement <= cabinet.m3_insert_length + 0.2:
            raise ValueError(
                f"Engagement de vis invalide pour {usage} : "
                f"{engagement:.1f} mm."
            )


def generate_cad_files() -> None:
    """Génère tous les fichiers STEP et STL."""

    print("Génération des modèles 3D...")
    print("")

    chassis_generator = Chassis()

    # Châssis complet de référence.
    full_chassis = chassis_generator.build_full()

    export(
        "chassis_full",
        full_chassis,
    )

    # Quatre modules imprimables.
    modules = chassis_generator.build_modules()

    for module_name, module_model in modules.items():
        export(
            f"chassis_{module_name}",
            module_model,
        )

    # Plaques d’assemblage.
    horizontal_joiner = JoinerPlate(
        orientation="horizontal",
    ).build()

    vertical_joiner = JoinerPlate(
        orientation="vertical",
    ).build()

    export(
        "joiner_horizontal_x2",
        horizontal_joiner,
    )

    export(
        "joiner_vertical_x2",
        vertical_joiner,
    )

    # Clé universelle d’alignement des sections de flanc.
    alignment_key = AlignmentKey().build()

    export(
        "side_panel_alignment_key_x28",
        alignment_key,
    )

    # Guides latéraux.
    left_guide = LaptopGuide(
        side="left",
    ).build()

    right_guide = LaptopGuide(
        side="right",
    ).build()

    export(
        "laptop_guide_left_x2",
        left_guide,
    )

    export(
        "laptop_guide_right_x2",
        right_guide,
    )

    # Butées arrière.
    rear_stop = LaptopRearStop().build()

    export(
        "laptop_rear_stop_x2",
        rear_stop,
    )

    # Butees avant necessaires au chassis incline.
    front_stop = LaptopFrontStop().build()

    export(
        "laptop_front_stop_x2",
        front_stop,
    )

    # Clips de câbles arrière.
    cable_clip = CableClip().build()

    export(
        "cable_clip_x2",
        cable_clip,
    )

    # Supports arrière de l’écran.
    screen_support = ScreenSupport().build()

    export(
        "screen_support_x2",
        screen_support,
    )

    # Capuchons TPU des supports d'écran.
    screen_support_pad = ScreenSupportPad().build()

    export(
        "screen_support_pad_x2",
        screen_support_pad,
    )

    # ============================================================
    # Panneau supérieur complet et modules imprimables
    # ============================================================

    top_panel_generator = TopPanel()

    export(
        "top_panel_full",
        top_panel_generator.build_full(),
    )

    for module_name, module_model in (
        top_panel_generator.build_modules().items()
    ):
        export(
            f"top_panel_{module_name}",
            module_model,
        )

    # ============================================================
    # Control Panel complet et modules imprimables
    # ============================================================

    control_panel_generator = ControlPanel()

    export(
        "control_panel_full",
        control_panel_generator.build_full(),
    )

    for module_name, module_model in (
        control_panel_generator.build_modules().items()
    ):
        export(
            f"control_panel_{module_name}",
            module_model,
        )

    # ============================================================
    # Facade I/O et insert USB-A amovible
    # ============================================================

    front_io_generator = FrontIOPanel()

    export(
        "front_io_panel_full",
        front_io_generator.build_full(),
    )

    for module_name, module_model in (
        front_io_generator.build_modules().items()
    ):
        export(
            f"front_io_panel_{module_name}",
            module_model,
        )

    front_io_insert = FrontIOInsert()

    export(
        "front_io_insert_usb_x1",
        front_io_insert.build_usb(),
    )

    export(
        "front_io_insert_blank_x1",
        front_io_insert.build_blank(),
    )

    # ============================================================
    # Bezel complet, modules et plaques centrales
    # ============================================================

    bezel_generator = Bezel()

    export(
        "bezel_full",
        bezel_generator.build_full(),
    )

    for module_name, module_model in (
        bezel_generator.build_modules().items()
    ):
        export(
            f"bezel_{module_name}",
            module_model,
        )

    export(
        "bezel_joiner_x2",
        BezelJoiner().build(),
    )

    # ============================================================
    # Flanc gauche complet et sections imprimables
    # ============================================================

    left_side_panel_generator = SidePanel(
        side="left",
    )

    left_side_panel = (
        left_side_panel_generator.build()
    )

    export(
        "side_panel_left",
        left_side_panel,
    )

    left_side_sections = (
        left_side_panel_generator
        .build_printable_sections()
    )

    for section_name, section_model in (
        left_side_sections.items()
    ):
        export(
            f"side_panel_left_{section_name}",
            section_model,
        )

    # ============================================================
    # Flanc droit complet et sections imprimables
    # ============================================================

    right_side_panel_generator = SidePanel(
        side="right",
    )

    right_side_panel = (
        right_side_panel_generator.build()
    )

    export(
        "side_panel_right",
        right_side_panel,
    )

    right_side_sections = (
        right_side_panel_generator
        .build_printable_sections()
    )

    for section_name, section_model in (
        right_side_sections.items()
    ):
        export(
            f"side_panel_right_{section_name}",
            section_model,
        )

    # Plaque universelle d’assemblage des sections de flanc.
    side_panel_joiner = SidePanelJoiner().build()

    export(
        "side_panel_joiner_x14",
        side_panel_joiner,
    )
    # Patin souple.
    pad = TPUPad().build()

    export(
        "tpu_pad_x6",
        pad,
    )

    # Éprouvette de calibration pour inserts thermiques M3.
    insert_test_coupon = InsertTestCoupon().build()

    export(
        "insert_test_coupon",
        insert_test_coupon,
    )

    # Éprouvette de calibration pour les vis M3.
    screw_test_coupon = M3ScrewTestCoupon().build()

    export(
        "m3_screw_test_coupon",
        screw_test_coupon,
    )


def generate_bom() -> None:
    """Génère la nomenclature générale du projet."""

    items = [
        BOMItem(
            category="Structure de borne",
            name="Clé d’alignement de flanc",
            quantity=28,
            material="PETG",
            reference="side_panel_alignment_key_x28.stl",
            notes=(
                "Deux clés par jonction, "
                "quatorze clés par flanc."
            ),
        ),
        BOMItem(
            category="Structure de borne",
            name="Plaque de jonction de flanc",
            quantity=14,
            material="PETG",
            reference="side_panel_joiner_x14.stl",
            notes=(
                "Sept plaques sur la face intérieure "
                "de chaque flanc."
            ),
        ),
        BOMItem(
            category="Visserie",
            name="Vis M3 × 6 mm à tête basse",
            quantity=22,
            material="Acier",
            reference="M3×6",
            notes=(
                "Plaques de jonction du châssis, du panneau "
                "supérieur, du Control Panel et du bezel ; "
                "insert USB-A."
            ),
        ),
        BOMItem(
            category="Visserie",
            name="Vis M3 × 8 mm à tête basse",
            quantity=12,
            material="Acier",
            reference="M3×8",
            notes=(
                "Guides, butées, supports d’écran et clips "
                "de câbles."
            ),
        ),
        BOMItem(
            category="Visserie",
            name="Vis M3 × 20 mm à tête basse",
            quantity=46,
            material="Acier",
            reference="M3×20",
            notes=(
                "Assemblage des flancs et toutes les fixations "
                "latérales à travers les flancs."
            ),
        ),
        BOMItem(
            category="Visserie",
            name="Insert thermique M3",
            quantity=80,
            material="Laiton",
            reference="M3, Ø4,6 × 5 mm",
            notes=(
                "Logements nominaux Ø4,6 × 5,2 mm ; valider "
                "sur l’éprouvette avant la série."
            ),
        ),
        BOMItem(
            category="Structure de borne",
            name="Flanc gauche",
            quantity=1,
            material="PETG ou panneau usiné",
            reference="side_panel_left.stl",
            notes=(
                "Prototype imprimé. La version finale pourra "
                "être découpée dans un panneau."
            ),
        ),
        BOMItem(
            category="Structure de borne",
            name="Flanc droit",
            quantity=1,
            material="PETG ou panneau usiné",
            reference="side_panel_right.stl",
            notes=(
                "Miroir exact du flanc gauche."
            ),
        ),
        BOMItem(
            category="Structure de borne",
            name="Sections imprimables du flanc gauche",
            quantity=6,
            material="PETG",
            reference="side_panel_left_*.stl",
            notes=(
                "Six sections constituant le flanc gauche."
            ),
        ),
        BOMItem(
            category="Structure de borne",
            name="Sections imprimables du flanc droit",
            quantity=6,
            material="PETG",
            reference="side_panel_right_*.stl",
            notes=(
                "Six sections constituant le flanc droit."
            ),
        ),
        BOMItem(
            category="Pièce imprimée",
            name="Support arrière de l’écran",
            quantity=2,
            material="PETG",
            reference="screen_support_x2.stl",
            notes=(
                "Installer le capuchon TPU dédié sur la "
                "surface en contact avec l’écran."
            ),
        ),
        BOMItem(
            category="Protection",
            name="Capuchon TPU de support d’écran",
            quantity=2,
            material="TPU 95A",
            reference="screen_support_pad_x2.stl",
            notes=(
                "Coiffe la surface PETG du support et protège "
                "le capot de l’écran."
            ),
        ),
        BOMItem(
            category="Pièce imprimée",
            name="Module gauche du panneau supérieur",
            quantity=1,
            material="PETG",
            reference="top_panel_left.stl",
            notes="Face extérieure imprimée contre le plateau.",
        ),
        BOMItem(
            category="Pièce imprimée",
            name="Module droit du panneau supérieur",
            quantity=1,
            material="PETG",
            reference="top_panel_right.stl",
            notes="Face extérieure imprimée contre le plateau.",
        ),
        BOMItem(
            category="Pièce imprimée",
            name="Module gauche du Control Panel",
            quantity=1,
            material="PETG",
            reference="control_panel_left.stl",
            notes="Surface vierge pour contrôleurs USB déportés.",
        ),
        BOMItem(
            category="Pièce imprimée",
            name="Module droit du Control Panel",
            quantity=1,
            material="PETG",
            reference="control_panel_right.stl",
            notes="Surface vierge pour contrôleurs USB déportés.",
        ),
        BOMItem(
            category="Pièce imprimée",
            name="Module gauche de la façade I/O",
            quantity=1,
            material="PETG",
            reference="front_io_panel_left.stl",
            notes="Fixé entre le flanc gauche et l'insert central.",
        ),
        BOMItem(
            category="Pièce imprimée",
            name="Module droit de la façade I/O",
            quantity=1,
            material="PETG",
            reference="front_io_panel_right.stl",
            notes="Fixé entre le flanc droit et l'insert central.",
        ),
        BOMItem(
            category="Pièce imprimée",
            name="Insert de façade pour deux USB-A",
            quantity=1,
            material="PETG",
            reference="front_io_insert_usb_x1.stl",
            notes=(
                "Découpes provisoires à confirmer selon les deux "
                "connecteurs USB-A retenus."
            ),
        ),
        BOMItem(
            category="Équipement",
            name="Rallonge USB-A femelle de panneau",
            quantity=2,
            material="",
            reference="À sélectionner",
            notes=(
                "Le modèle exact détermine les dimensions finales "
                "de l'insert amovible."
            ),
        ),
        BOMItem(
            category="Pièce imprimée",
            name="Demi-bezel gauche",
            quantity=1,
            material="PETG",
            reference="bezel_left.stl",
            notes="Cadre amovible autour de l'écran du portable.",
        ),
        BOMItem(
            category="Pièce imprimée",
            name="Demi-bezel droit",
            quantity=1,
            material="PETG",
            reference="bezel_right.stl",
            notes="Cadre amovible autour de l'écran du portable.",
        ),
        BOMItem(
            category="Pièce imprimée",
            name="Plaque de jonction du bezel",
            quantity=2,
            material="PETG",
            reference="bezel_joiner_x2.stl",
            notes="Plaques encastrées sur la face avant du bezel.",
        ),
        BOMItem(
            category="Pièce imprimée",
            name="Module de châssis avant gauche",
            quantity=1,
            material="PETG",
            reference="chassis_front_left.stl",
        ),
        BOMItem(
            category="Pièce imprimée",
            name="Module de châssis avant droit",
            quantity=1,
            material="PETG",
            reference="chassis_front_right.stl",
        ),
        BOMItem(
            category="Pièce imprimée",
            name="Module de châssis arrière gauche",
            quantity=1,
            material="PETG",
            reference="chassis_rear_left.stl",
        ),
        BOMItem(
            category="Pièce imprimée",
            name="Module de châssis arrière droit",
            quantity=1,
            material="PETG",
            reference="chassis_rear_right.stl",
        ),
        BOMItem(
            category="Pièce imprimée",
            name="Plaque de jonction horizontale",
            quantity=6,
            material="PETG",
            reference="joiner_horizontal_x2.stl",
            notes=(
                "Deux plaques pour le châssis, deux pour le panneau "
                "supérieur et deux pour le Control Panel."
            ),
        ),
        BOMItem(
            category="Pièce imprimée",
            name="Plaque de jonction verticale",
            quantity=2,
            material="PETG",
            reference="joiner_vertical_x2.stl",
        ),
        BOMItem(
            category="Pièce imprimée",
            name="Guide latéral gauche",
            quantity=2,
            material="PETG",
            reference="laptop_guide_left_x2.stl",
        ),
        BOMItem(
            category="Pièce imprimée",
            name="Guide latéral droit",
            quantity=2,
            material="PETG",
            reference="laptop_guide_right_x2.stl",
        ),
        BOMItem(
            category="Pièce imprimée",
            name="Butée arrière",
            quantity=2,
            material="PETG",
            reference="laptop_rear_stop_x2.stl",
        ),
        BOMItem(
            category="Pièce imprimée",
            name="Butée avant",
            quantity=2,
            material="PETG",
            reference="laptop_front_stop_x2.stl",
            notes="Retient le portable sur le châssis incliné.",
        ),
        BOMItem(
            category="Pièce imprimée",
            name="Clip de câble arrière",
            quantity=2,
            material="PETG",
            reference="cable_clip_x2.stl",
        ),
        BOMItem(
            category="Outil de calibration",
            name="Éprouvette pour inserts thermiques M3",
            quantity=1,
            material="PETG",
            reference="insert_test_coupon.stl",
            notes=(
                "À imprimer avant le châssis pour choisir "
                "le meilleur diamètre de logement."
            ),
        ),
        BOMItem(
            category="Outil de calibration",
            name="Éprouvette de passage des vis M3",
            quantity=1,
            material="PETG",
            reference="m3_screw_test_coupon.stl",
            notes=(
                "Permet de choisir le diamètre réel des "
                "trous traversants et de tester les têtes de vis."
            ),
        ),
        BOMItem(
            category="Pièce imprimée",
            name="Patin antidérapant",
            quantity=6,
            material="TPU",
            reference="tpu_pad_x6.stl",
        ),
        BOMItem(
            category="Équipement",
            name="Ordinateur portable",
            quantity=1,
            material="",
            reference="ASUS R753UX-T4039T",
            notes="Dimensions déclarées : 415 × 275 × 32 mm.",
        ),

    ]

    write_bom(
        items,
        DOCS_DIRECTORY / "BOM.csv",
    )


def generate_print_list() -> None:
    """Génère les recommandations d’impression."""

    petg_common = {
        "material": "PETG",
        "layer_height": "0,20 mm",
        "walls": 4,
        "supports": "Non, sauf indication du trancheur",
    }

    items = [
        PrintItem(
            file_name="side_panel_alignment_key_x28.stl",
            part_name="Clé d’alignement de flanc",
            quantity=28,
            material="PETG",
            layer_height="0,20 mm",
            walls=4,
            infill="60 %",
            supports="Non",
            notes=(
                "Imprimer à plat. Tester une clé avant "
                "d’imprimer les vingt-huit exemplaires."
            ),
        ),
        PrintItem(
            file_name="side_panel_joiner_x14.stl",
            part_name="Plaque de jonction de flanc",
            quantity=14,
            material="PETG",
            layer_height="0,20 mm",
            walls=5,
            infill="50 %",
            supports="Non",
            notes=(
                "Imprimer à plat, logements d’inserts "
                "orientés vers le haut."
            ),
        ),
         PrintItem(
            file_name="side_panel_left_*.stl",
            part_name=(
                "Sections imprimables du flanc gauche"
            ),
            quantity=6,
            material="PETG",
            layer_height="0,28 mm",
            walls=5,
            infill="15 %",
            supports="Non",
            notes=(
                "Imprimer chaque section à plat. "
                "Ne pas assembler définitivement avant "
                "l’ajout des fixations mécaniques."
            ),
        ),
        PrintItem(
            file_name="side_panel_right_*.stl",
            part_name=(
                "Sections imprimables du flanc droit"
            ),
            quantity=6,
            material="PETG",
            layer_height="0,28 mm",
            walls=5,
            infill="15 %",
            supports="Non",
            notes=(
                "Imprimer chaque section à plat. "
                "Vérifier que le miroir correspond au côté droit."
            ),
        ),
        PrintItem(
            file_name="top_panel_left.stl",
            part_name="Panneau supérieur gauche",
            quantity=1,
            infill="20 %",
            notes=(
                "Imprimer la peau extérieure contre le plateau. "
                "Aucun support."
            ),
            **petg_common,
        ),
        PrintItem(
            file_name="top_panel_right.stl",
            part_name="Panneau supérieur droit",
            quantity=1,
            infill="20 %",
            notes=(
                "Imprimer la peau extérieure contre le plateau. "
                "Aucun support."
            ),
            **petg_common,
        ),
        PrintItem(
            file_name="control_panel_left.stl",
            part_name="Control Panel gauche",
            quantity=1,
            infill="25 %",
            notes=(
                "Imprimer la surface visible contre le plateau. "
                "Aucun support."
            ),
            **petg_common,
        ),
        PrintItem(
            file_name="control_panel_right.stl",
            part_name="Control Panel droit",
            quantity=1,
            infill="25 %",
            notes=(
                "Imprimer la surface visible contre le plateau. "
                "Aucun support."
            ),
            **petg_common,
        ),
        PrintItem(
            file_name="front_io_panel_left.stl",
            part_name="Façade I/O gauche",
            quantity=1,
            infill="30 %",
            notes="Imprimer la face visible contre le plateau.",
            **petg_common,
        ),
        PrintItem(
            file_name="front_io_panel_right.stl",
            part_name="Façade I/O droite",
            quantity=1,
            infill="30 %",
            notes="Imprimer la face visible contre le plateau.",
            **petg_common,
        ),
        PrintItem(
            file_name="front_io_insert_usb_x1.stl",
            part_name="Insert amovible pour deux USB-A",
            quantity=1,
            infill="35 %",
            notes=(
                "Prototype dimensionnel. Confirmer les découpes "
                "avec les connecteurs avant l'impression définitive."
            ),
            **petg_common,
        ),
        PrintItem(
            file_name="bezel_left.stl",
            part_name="Demi-bezel gauche",
            quantity=1,
            infill="20 %",
            notes="Imprimer la face visible contre le plateau.",
            **petg_common,
        ),
        PrintItem(
            file_name="bezel_right.stl",
            part_name="Demi-bezel droit",
            quantity=1,
            infill="20 %",
            notes="Imprimer la face visible contre le plateau.",
            **petg_common,
        ),
        PrintItem(
            file_name="bezel_joiner_x2.stl",
            part_name="Plaque de jonction du bezel",
            quantity=2,
            infill="50 %",
            notes="Imprimer à plat, logements de tête vers le haut.",
            **petg_common,
        ),
        PrintItem(
            file_name="screen_support_x2.stl",
            part_name="Support arrière de l’écran",
            quantity=2,
            material="PETG",
            layer_height="0,20 mm",
            walls=5,
            infill="40 %",
            supports=(
                "Probablement nécessaires sous la "
                "surface supérieure"
            ),
            notes=(
                "Imprimer les deux pièces dans la même "
                "orientation. Vérifier l’aperçu du trancheur."
            ),
        ),
        PrintItem(
            file_name="screen_support_pad_x2.stl",
            part_name="Capuchon de support d’écran",
            quantity=2,
            material="TPU 95A",
            layer_height="0,20 mm",
            walls=3,
            infill="100 %",
            supports="Non",
            notes=(
                "Imprimer ouverture vers le haut. Tester le montage "
                "sur un support avant d’installer l’écran."
            ),
        ),
        PrintItem(
            file_name="m3_screw_test_coupon.stl",
            part_name="Éprouvette de passage des vis M3",
            quantity=1,
            material="PETG",
            layer_height="0,20 mm",
            walls=4,
            infill="40 %",
            supports="Non",
            notes=(
                "Imprimer avec les mêmes réglages que "
                "les pièces mécaniques définitives."
            ),
        ),
        PrintItem(
            file_name="chassis_front_left.stl",
            part_name="Châssis avant gauche",
            quantity=1,
            infill="25 %",
            notes="Imprimer à plat.",
            **petg_common,
        ),
        PrintItem(
            file_name="chassis_front_right.stl",
            part_name="Châssis avant droit",
            quantity=1,
            infill="25 %",
            notes="Imprimer à plat.",
            **petg_common,
        ),
        PrintItem(
            file_name="chassis_rear_left.stl",
            part_name="Châssis arrière gauche",
            quantity=1,
            infill="25 %",
            notes="Imprimer à plat.",
            **petg_common,
        ),
        PrintItem(
            file_name="chassis_rear_right.stl",
            part_name="Châssis arrière droit",
            quantity=1,
            infill="25 %",
            notes="Imprimer à plat.",
            **petg_common,
        ),
        PrintItem(
            file_name="joiner_horizontal_x2.stl",
            part_name="Plaque de jonction horizontale",
            quantity=6,
            infill="40 %",
            notes=(
                "Deux plaques pour le châssis, deux pour le panneau "
                "supérieur et deux pour le Control Panel."
            ),
            **petg_common,
        ),
        PrintItem(
            file_name="joiner_vertical_x2.stl",
            part_name="Plaque de jonction verticale",
            quantity=2,
            infill="40 %",
            notes="Zone mécanique fortement sollicitée.",
            **petg_common,
        ),
        PrintItem(
            file_name="laptop_guide_left_x2.stl",
            part_name="Guide latéral gauche",
            quantity=2,
            infill="30 %",
            notes="Paroi verticale orientée vers le portable.",
            **petg_common,
        ),
        PrintItem(
            file_name="laptop_guide_right_x2.stl",
            part_name="Guide latéral droit",
            quantity=2,
            infill="30 %",
            notes="Paroi verticale orientée vers le portable.",
            **petg_common,
        ),
        PrintItem(
            file_name="laptop_rear_stop_x2.stl",
            part_name="Butée arrière",
            quantity=2,
            infill="30 %",
            notes="Imprimer sur la base.",
            **petg_common,
        ),
        PrintItem(
            file_name="laptop_front_stop_x2.stl",
            part_name="Butee avant",
            quantity=2,
            infill="35 %",
            notes="Imprimer sur la base. Piece sollicitee par la pente.",
            **petg_common,
        ),
        PrintItem(
            file_name="cable_clip_x2.stl",
            part_name="Clip de câble",
            quantity=2,
            infill="35 %",
            notes="Utiliser au moins quatre parois.",
            **petg_common,
        ),
        PrintItem(
            file_name="tpu_pad_x6.stl",
            part_name="Patin antidérapant",
            quantity=6,
            material="TPU 95A",
            layer_height="0,20 mm",
            walls=3,
            infill="20 %",
            supports="Non",
            notes="Imprimer lentement.",
        ),
    ]

    write_print_list(
        items,
        DOCS_DIRECTORY / "print_list.csv",
    )


def generate_hardware_list() -> None:
    """Génère la liste de visserie."""

    def screw_specification(length: int) -> str:
        return (
            f"M3 × {length} mm, tête basse six pans creux, "
            f"Ø tête ≤ {cabinet.m3_screw_head_max_diameter:g} mm, "
            f"hauteur ≤ {cabinet.m3_screw_head_max_height:g} mm"
        )

    items = [
        HardwareItem(
            name="Insert thermique M3",
            quantity=28,
            specification=(
                "M3, diamètre extérieur selon config.py"
            ),
            usage=(
                "Plaques d’assemblage des sections de flanc"
            ),
        ),
        HardwareItem(
            name="Vis M3",
            quantity=28,
            specification=screw_specification(
                cabinet.m3_screw_side_length
            ),
            usage=(
                "Assemblage des sections de flanc"
            ),
            notes=(
                "M3×20 : 15,6 mm traversés après lamage et "
                "4,4 mm d’engagement dans l’insert."
            ),
        ),
        HardwareItem(
            name="Insert thermique M3",
            quantity=2,
            specification=(
                "M3, diamètre extérieur selon config.py"
            ),
            usage="Supports arrière de l’écran",
        ),
        HardwareItem(
            name="Vis M3",
            quantity=2,
            specification=screw_specification(
                cabinet.m3_screw_accessory_length
            ),
            usage="Supports arrière de l’écran",
        ),
        HardwareItem(
            name="Insert thermique M3",
            quantity=8,
            specification="M3, diamètre extérieur selon config.py",
            usage="Assemblage des quatre modules du châssis",
        ),
        HardwareItem(
            name="Vis M3",
            quantity=8,
            specification=screw_specification(
                cabinet.m3_screw_short_length
            ),
            usage="Plaques de jonction du châssis",
            notes=(
                "M3×6 : 1,8 mm traversé après lamage et "
                "4,2 mm d’engagement dans l’insert."
            ),
        ),
        HardwareItem(
            name="Insert thermique M3",
            quantity=4,
            specification="M3, diamètre extérieur selon config.py",
            usage="Fixation haute du châssis entre les flancs",
        ),
        HardwareItem(
            name="Vis M3",
            quantity=4,
            specification=screw_specification(
                cabinet.m3_screw_side_length
            ),
            usage="Fixation latérale du châssis",
        ),
        HardwareItem(
            name="Insert thermique M3",
            quantity=8,
            specification="M3, diamètre extérieur selon config.py",
            usage=(
                "Jonction centrale et fixation latérale "
                "du panneau supérieur"
            ),
        ),
        HardwareItem(
            name="Vis M3",
            quantity=4,
            specification=screw_specification(
                cabinet.m3_screw_short_length
            ),
            usage="Plaques centrales du panneau supérieur",
        ),
        HardwareItem(
            name="Vis M3",
            quantity=4,
            specification=screw_specification(
                cabinet.m3_screw_side_length
            ),
            usage="Fixation latérale du panneau supérieur",
        ),
        HardwareItem(
            name="Insert thermique M3",
            quantity=8,
            specification="M3, diamètre extérieur selon config.py",
            usage=(
                "Jonction centrale et fixation latérale "
                "du Control Panel"
            ),
        ),
        HardwareItem(
            name="Vis M3",
            quantity=4,
            specification=screw_specification(
                cabinet.m3_screw_short_length
            ),
            usage="Plaques centrales du Control Panel",
        ),
        HardwareItem(
            name="Vis M3",
            quantity=4,
            specification=screw_specification(
                cabinet.m3_screw_side_length
            ),
            usage="Fixation latérale du Control Panel",
        ),
        HardwareItem(
            name="Insert thermique M3",
            quantity=2,
            specification="M3, diamètre extérieur selon config.py",
            usage="Fixation latérale de la façade I/O",
        ),
        HardwareItem(
            name="Vis M3",
            quantity=2,
            specification=screw_specification(
                cabinet.m3_screw_side_length
            ),
            usage="Fixation de la façade I/O dans les flancs",
        ),
        HardwareItem(
            name="Insert thermique M3",
            quantity=2,
            specification="M3, diamètre extérieur selon config.py",
            usage="Fixation de l'insert USB-A amovible",
        ),
        HardwareItem(
            name="Vis M3",
            quantity=2,
            specification=screw_specification(
                cabinet.m3_screw_short_length
            ),
            usage="Insert USB-A de la façade",
        ),
        HardwareItem(
            name="Insert thermique M3",
            quantity=4,
            specification="M3, diamètre extérieur selon config.py",
            usage="Fixation latérale du bezel",
        ),
        HardwareItem(
            name="Vis M3",
            quantity=4,
            specification=screw_specification(
                cabinet.m3_screw_side_length
            ),
            usage="Fixation du bezel dans les flancs",
        ),
        HardwareItem(
            name="Insert thermique M3",
            quantity=4,
            specification="M3, diamètre extérieur selon config.py",
            usage="Jonction centrale des deux demi-bezels",
        ),
        HardwareItem(
            name="Vis M3",
            quantity=4,
            specification=screw_specification(
                cabinet.m3_screw_short_length
            ),
            usage="Plaques de jonction du bezel",
        ),
        HardwareItem(
            name="Insert thermique M3",
            quantity=4,
            specification="M3, diamètre extérieur selon config.py",
            usage="Guides latéraux du portable",
        ),
        HardwareItem(
            name="Vis M3",
            quantity=4,
            specification=screw_specification(
                cabinet.m3_screw_accessory_length
            ),
            usage="Guides latéraux du portable",
        ),
        HardwareItem(
            name="Insert thermique M3",
            quantity=2,
            specification="M3, diamètre extérieur selon config.py",
            usage="Butées arrière du portable",
        ),
        HardwareItem(
            name="Vis M3",
            quantity=2,
            specification=screw_specification(
                cabinet.m3_screw_accessory_length
            ),
            usage="Butées arrière du portable",
        ),
        HardwareItem(
            name="Insert thermique M3",
            quantity=2,
            specification="M3, diamètre extérieur selon config.py",
            usage="Butées avant du portable",
        ),
        HardwareItem(
            name="Vis M3",
            quantity=2,
            specification=screw_specification(
                cabinet.m3_screw_accessory_length
            ),
            usage="Butées avant du portable",
        ),
        HardwareItem(
            name="Insert thermique M3",
            quantity=2,
            specification="M3, diamètre extérieur selon config.py",
            usage="Clips de câbles arrière",
        ),
        HardwareItem(
            name="Vis M3",
            quantity=2,
            specification=screw_specification(
                cabinet.m3_screw_accessory_length
            ),
            usage="Clips de câbles arrière",
        ),
    ]

    write_hardware_list(
        items,
        DOCS_DIRECTORY / "hardware.csv",
    )


def generate_assembly_guide() -> None:
    """Génère le premier guide d’assemblage."""

    steps = [
        (
            "Imprimer l’éprouvette de calibration des inserts M3. "
            "Tester les cinq logements et noter celui qui maintient "
            "correctement l’insert sans fissurer le PETG."
        ),

        (
            "Reporter le diamètre retenu dans config.py avant de "
            "générer et d’imprimer les modules définitifs du châssis."
        ),
        (
            "Imprimer l’éprouvette de passage des vis M3. "
            "Tester chaque trou avec les vis réellement utilisées "
            "et retenir le diamètre offrant un passage libre sans "
            "jeu excessif."
        ),
        (
            "Reporter le diamètre de passage retenu dans les "
            "paramètres de vis de config.py. Vérifier également "
            "que les têtes de vis entrent complètement dans les "
            "logements de 6,5 mm."
        ),
        (
            "Ouvrir les fichiers des flancs gauche et droit dans "
            "le logiciel de CAO ou le trancheur. Vérifier la "
            "silhouette générale, l’inclinaison du panel de "
            "contrôle et l’inclinaison de la zone écran."
        ),
        (
            "Ne pas lancer l’impression complète des flancs à "
            "cette étape. Ils servent d’abord à valider les "
            "dimensions générales de la borne."
        ),
        (
            "Charger les douze sections de flanc dans le "
            "trancheur et vérifier que chaque pièce tient sur "
            "le plateau d’impression."
        ),
        (
            "Placer provisoirement les six sections de chaque "
            "côté sur une surface plane afin de reconstruire "
            "la silhouette complète du flanc."
        ),
        (
            "Imprimer les quatorze plaques de jonction de flanc "
            "et installer deux inserts thermiques M3 Ø4,6 × 5 mm "
            "dans chaque plaque."
        ),
        (
            "Poser les six sections du flanc gauche face extérieure "
            "contre une surface plane. Placer les sept plaques sur "
            "la face intérieure, au-dessus des différents joints."
        ),
        (
            "Engager les quatorze vis M3×20 du flanc gauche sans "
            "les serrer complètement. Aligner soigneusement le "
            "contour puis serrer progressivement."
        ),
        (
            "Répéter l’opération pour le flanc droit. Vérifier que "
            "les deux flancs sont parfaitement symétriques avant "
            "de poursuivre l’assemblage de la borne."
        ),
        (
            "Imprimer les modules gauche et droit du panneau supérieur "
            "avec la peau extérieure contre le plateau."
        ),
        (
            "Installer les quatre inserts de jonction centrale et les "
            "quatre inserts latéraux du panneau supérieur."
        ),
        (
            "Assembler les deux modules du panneau supérieur avec deux "
            "plaques horizontales et quatre vis M3×6. Serrer "
            "progressivement sur une surface plane."
        ),
        (
            "Placer le panneau supérieur entre les flancs puis engager "
            "les quatre vis M3×20 latérales depuis les faces extérieures."
        ),
        (
            "Imprimer les quatre modules du châssis et vérifier qu’ils "
            "peuvent être placés ensemble sans chevauchement."
        ),
        (
            "Installer les inserts thermiques M3 dans les bossages du "
            "châssis. Chauffer modérément l’insert et l’enfoncer bien droit."
        ),
        (
            "Assembler les quatre modules avec les deux plaques de jonction "
            "horizontales, les deux plaques verticales et huit vis M3×6."
        ),
        (
            "Installer les quatre inserts latéraux dans les bossages "
            "du châssis."
        ),
        (
            "Placer le châssis entre les flancs à 12°, dans l'axe des "
            "quatre perçages latéraux, puis serrer progressivement "
            "les quatre vis M3×20."
        ),
        (
            "Installer les six patins TPU sous le châssis et vérifier que "
            "l’ensemble ne bascule pas."
        ),
        (
            "Placer le portable sans le fixer afin de vérifier son centrage, "
            "les dégagements et l’accès à ses connecteurs."
        ),
        (
            "Vérifier qu’un dégagement normal minimal de 8 mm reste "
            "disponible entre le dessus du portable et les renforts "
            "intérieurs du Control Panel."
        ),
        (
            "Imprimer les deux modules du Control Panel avec la surface "
            "visible contre le plateau."
        ),
        (
            "Installer ses huit inserts, assembler les deux modules avec "
            "deux plaques horizontales et quatre vis M3×6, puis fixer "
            "le panel entre les flancs avec quatre vis M3×20."
        ),
        (
            "Imprimer les deux modules de façade I/O et l'insert central. "
            "Installer les deux inserts latéraux et les deux inserts de "
            "fixation de l'insert USB-A."
        ),
        (
            "Réunir les deux demi-façades avec l'insert central, puis fixer "
            "l'insert avec deux vis M3×6 et l'ensemble entre les flancs "
            "avec deux vis M3×20. Ne monter les rallonges USB-A qu'après "
            "confirmation de leurs dimensions réelles."
        ),
        (
            "Installer les guides latéraux gauche et droit avec quatre "
            "vis M3×8. Laisser un léger jeu afin de ne pas comprimer "
            "la coque du portable."
        ),
        (
            "Installer les deux butées arrière avec deux vis M3×8 et "
            "vérifier que le portable ne peut plus reculer."
        ),
        (
            "Installer les deux butées avant avec deux vis M3×8 avant "
            "de poser le portable. Vérifier qu'elles retiennent son bord "
            "avant sans masquer le clavier ni comprimer la coque."
        ),
        (
            "Installer provisoirement les deux supports arrière "
            "de l’écran avec deux vis M3×8. Coiffer chaque surface "
            "de contact avec un capuchon TPU, ouverture orientée "
            "vers le support."
        ),
        (
            "Ouvrir lentement l’écran du portable jusqu’à ce qu’il "
            "repose sur les deux supports. Vérifier que la pression "
            "est répartie et que le capot ne se déforme pas."
        ),
        (
            "Imprimer les deux demi-bezels et les deux plaques centrales. "
            "Installer les quatre inserts de jonction puis assembler le "
            "cadre avec quatre vis M3×6 sur une surface plane."
        ),
        (
            "Présenter le bezel devant l'écran ouvert, vérifier le jeu de "
            "2 mm autour de la zone visible, puis engager les quatre vis "
            "M3×20 latérales depuis l'extérieur des flancs."
        ),
        (
            "Installer les clips de câbles avec deux vis M3×8 puis "
            "organiser les câbles sans bloquer les grilles de ventilation."
        ),
        (
            "Tester une clé d’alignement dans un logement. "
            "La clé doit entrer sans forcer et sans jeu excessif."
        ),
        (
            "Installer deux clés dans chaque jonction du flanc "
            "gauche, puis rapprocher les sections jusqu’à obtenir "
            "un contour parfaitement aligné."
        ),
        (
            "Installer ensuite les plaques de jonction et engager "
            "les vis M3×20 sans serrer complètement."
        ),
        (
            "Répéter l’installation des clés et des plaques sur "
            "le flanc droit."
        ),
        (
            "Retirer une dernière fois le portable, contrôler toute la "
            "visserie, puis effectuer l’installation définitive."
        ),
    ]

    write_assembly_guide(
        steps,
        DOCS_DIRECTORY / "assembly.md",
        fasteners=[
            "22 vis M3×6 mm pour les plaques de jonction et "
            "l’insert USB-A.",
            "12 vis M3×8 mm pour les accessoires du châssis.",
            "46 vis M3×20 mm pour les flancs et toutes les "
            "fixations latérales.",
            "80 inserts thermiques M3, corps nominal "
            "Ø4,6 × 5 mm.",
            "Toutes les vis : tête basse six pans creux, "
            "Ø de tête ≤6,5 mm et hauteur de tête ≤2,2 mm. "
            "La longueur est mesurée sous tête.",
        ],
    )
	

def generate_documentation() -> None:
    """Génère tous les documents du projet."""

    validate_fastener_plan()

    print("")
    print("Génération de la documentation...")

    generate_bom()
    generate_print_list()
    generate_hardware_list()
    generate_assembly_guide()

    print("  - output/docs/BOM.csv")
    print("  - output/docs/print_list.csv")
    print("  - output/docs/hardware.csv")
    print("  - output/docs/assembly.md")


def main() -> None:
    """Point d’entrée principal du générateur."""

    print("OpenDock Arcade")
    print("================")
    print("")

    generate_cad_files()
    generate_documentation()

    print("")
    print("Génération terminée.")
    print("")
    print("Quantités à imprimer :")
    print("  - flanc gauche complet de référence : 1")
    print("  - sections du flanc gauche : 6")
    print("  - flanc droit complet de référence : 1")
    print("  - sections du flanc droit : 6")
    print("  - éprouvette pour inserts M3 : 1")
    print("  - éprouvette de passage des vis M3 : 1")
    print("  - module de châssis : 4 pièces")
    print("  - module de panneau supérieur : 2")
    print("  - module de Control Panel : 2")
    print("  - module de façade I/O : 2")
    print("  - insert central USB-A : 1")
    print("  - demi-bezel : 2")
    print("  - plaque de jonction du bezel : 2")
    print("  - plaque horizontale : 6")
    print("  - plaque verticale : 2")
    print("  - guide latéral gauche : 2")
    print("  - guide latéral droit : 2")
    print("  - butée arrière : 2")
    print("  - butée avant : 2")
    print("  - clip de câble arrière : 2")
    print("  - patin TPU : 6")
    print("  - support arrière de l’écran : 2")
    print("  - capuchon TPU de support d’écran : 2")
    print("  - plaque de jonction de flanc : 14")
    print("")
    print("Visserie totale actuelle :")
    print("  - vis M3×6 à tête basse : 22")
    print("  - vis M3×8 à tête basse : 12")
    print("  - vis M3×20 à tête basse : 46")
    print("  - inserts thermiques M3 Ø4,6 × 5 mm : 80")


if __name__ == "__main__":
    main()
