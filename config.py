from dataclasses import dataclass


@dataclass(frozen=True)
class Laptop:
    width: float = 415.0
    depth: float = 275.0
    height: float = 32.0

    visible_screen_width: float = 384.0
    visible_screen_height: float = 217.0

    bezel_width: float = 415.0
    bezel_height: float = 258.0
    screen_thickness: float = 8.0


@dataclass(frozen=True)
class Cabinet:
    # Visserie de reference.
    # Les longueurs sont mesurees sous tete.
    m3_screw_short_length: int = 6
    m3_screw_accessory_length: int = 8
    m3_screw_side_length: int = 20
    m3_screw_head_max_diameter: float = 6.5
    m3_screw_head_max_height: float = 2.2
    m3_insert_outer_diameter: float = 4.6
    m3_insert_length: float = 5.0

    # Châssis général
    base_width: float = 475.0
    base_depth: float = 340.0
    base_thickness: float = 6.0

    rail_width: float = 18.0
    rail_height: float = 20.0
    crossbar_width: float = 22.0

    # Nervures sous les traverses
    rib_width: float = 6.0
    rib_height: float = 12.0
    rib_end_margin: float = 12.0

    # Découpage pour impression
    split_gap: float = 0.4
    split_margin: float = 5.0

    # Assemblage des quatre modules
    joiner_plate_length: float = 64.0
    joiner_plate_width: float = 24.0
    joiner_plate_thickness: float = 4.0

    joiner_hole_spacing: float = 40.0

    joiner_boss_diameter: float = 12.0
    joiner_boss_height: float = 8.0

    joiner_screw_diameter: float = 3.4
    joiner_screw_head_diameter: float = 6.5
    joiner_screw_head_depth: float = 2.2

    joiner_insert_diameter: float = 4.6
    joiner_insert_depth: float = 5.2

    # Position des plaques
    joiner_front_y: float = -110.0
    joiner_rear_y: float = 115.0
    joiner_side_x: float = 219.0

    # Fixation du châssis entre les flancs.
    chassis_side_mount_y: float = 100.0
    chassis_side_mount_boss_depth: float = 12.0
    chassis_side_mount_boss_width: float = 16.0
    chassis_side_mount_boss_height: float = 12.0

    chassis_side_mount_screw_diameter: float = 3.4
    chassis_side_mount_screw_head_diameter: float = 6.5
    chassis_side_mount_screw_head_depth: float = 2.4

    chassis_side_mount_insert_diameter: float = 4.6
    chassis_side_mount_insert_depth: float = 5.2

    # Inclinaison du chassis dans la borne. La piece reste imprimee
    # a plat puis est montee parallelement au Control Panel.
    chassis_installation_angle: float = 12.0

    # ============================================================
    # Flancs de la borne
    # ============================================================

    side_panel_thickness: float = 18.0

    side_panel_height: float = 620.0
    side_panel_depth: float = 470.0

    # Hauteur du bord avant du panel de contrôle.
    side_panel_control_front_height: float = 220.0

    # Profondeur horizontale du panel de contrôle.
    side_panel_control_depth: float = 210.0

    # Inclinaison du panel de contrôle par rapport à l’horizontale.
    side_panel_control_angle: float = 12.0

    # Hauteurs inférieure et supérieure de la zone écran.
    side_panel_screen_bottom_height: float = 300.0
    side_panel_screen_top_height: float = 540.0

    # Inclinaison de l’écran par rapport à l’horizontale.
    side_panel_screen_angle: float = 68.0

    # Position avant du sommet de la borne.
    # La valeur est mesurée depuis l’avant de la borne.
    side_panel_top_front_x: float = 330.0

    side_panel_front_radius: float = 35.0
    side_panel_top_radius: float = 30.0

    # Guides latéraux du portable
    guide_length: float = 52.0
    guide_base_width: float = 28.0
    guide_base_thickness: float = 5.0
    guide_wall_thickness: float = 5.0
    guide_height: float = 22.0
    guide_corner_radius: float = 3.0

    guide_mount_x: float = 228.0
    guide_front_y: float = -75.0
    guide_rear_y: float = 75.0

    guide_screw_diameter: float = 3.4
    guide_screw_head_diameter: float = 6.5
    guide_screw_head_depth: float = 2.2

    guide_insert_diameter: float = 4.6
    guide_insert_depth: float = 5.2
    guide_boss_diameter: float = 12.0
    guide_boss_height: float = 8.0

    fillet: float = 4.0
    clearance: float = 2.0

    # ============================================================
    # Assemblage mécanique des sections de flanc
    # ============================================================

    side_panel_joiner_length: float = 60.0
    side_panel_joiner_width: float = 20.0
    side_panel_joiner_thickness: float = 6.0

    # Distance entre le centre de la plaque et chaque vis.
    side_panel_joiner_hole_offset: float = 20.0

    side_panel_joiner_screw_diameter: float = 3.4
    side_panel_joiner_screw_head_diameter: float = 6.5
    side_panel_joiner_screw_head_depth: float = 2.4

    side_panel_joiner_insert_diameter: float = 4.6
    side_panel_joiner_insert_depth: float = 5.2

    side_panel_joiner_corner_radius: float = 3.0

    # ============================================================
    # Découpe imprimable des flancs
    # ============================================================

    # Jeu géométrique utilisé lors de la découpe booléenne.
    side_panel_section_overlap: float = 0.20

    # Première limite verticale.
    side_panel_lower_split_height: float = 207.0

    # Deuxième limite verticale.
    side_panel_middle_split_height: float = 414.0

    # Séparation avant/arrière des sections basses et centrales.
    side_panel_main_split_x: float = 235.0

    # Séparation des deux sections supérieures.
    side_panel_upper_split_x: float = 352.0

    # ============================================================
    # Clés d'alignement des sections de flanc
    # ============================================================

    side_panel_alignment_key_length: float = 32.0
    side_panel_alignment_key_width: float = 10.0
    side_panel_alignment_key_thickness: float = 3.0

    side_panel_alignment_key_clearance: float = 0.4
    side_panel_alignment_key_offset: float = 25.0

    side_panel_alignment_key_corner_radius: float = 2.0
    side_panel_alignment_key_chamfer: float = 0.6

    # ============================================================
    # Panneau supérieur
    # ============================================================

    # Le panneau est installé entre les deux flancs.
    top_panel_width: float = 475.0
    top_panel_depth: float = 140.0

    # Peau extérieure et structure nervurée intérieure.
    top_panel_thickness: float = 6.0
    top_panel_skin_thickness: float = 2.4
    top_panel_frame_width: float = 14.0
    top_panel_rib_width: float = 6.0

    # Découpage gauche/droite pour le plateau de la Bambu Lab A1.
    top_panel_split_gap: float = 0.4

    # Deux plaques de jonction existantes traversent la séparation.
    top_panel_joiner_y: float = 35.0
    top_panel_joiner_boss_diameter: float = 12.0
    top_panel_joiner_boss_height: float = 8.0

    # Fixation du panneau entre les flancs.
    top_panel_mount_offset: float = 35.0
    top_panel_mount_boss_depth: float = 12.0
    top_panel_mount_boss_width: float = 16.0
    top_panel_mount_boss_height: float = 12.0

    top_panel_mount_screw_diameter: float = 3.4
    top_panel_mount_screw_head_diameter: float = 6.5
    top_panel_mount_screw_head_depth: float = 2.4

    top_panel_mount_insert_diameter: float = 4.6
    top_panel_mount_insert_depth: float = 5.2

    # ============================================================
    # Panel de contrôle
    # ============================================================

    # Le panel suit exactement la pente définie par les flancs.
    control_panel_width: float = 475.0
    control_panel_skin_thickness: float = 3.0
    control_panel_structure_height: float = 8.0
    control_panel_frame_width: float = 14.0
    control_panel_rib_width: float = 6.0
    control_panel_split_gap: float = 0.4

    # Deux plaques horizontales relient les modules.
    control_panel_joiner_y: float = 70.0
    control_panel_joiner_boss_diameter: float = 12.0
    control_panel_joiner_boss_height: float = 10.0

    # Fixation entre les flancs.
    control_panel_mount_offset: float = 42.0
    control_panel_mount_boss_depth: float = 12.0
    control_panel_mount_boss_width: float = 16.0
    control_panel_mount_boss_height: float = 12.0

    control_panel_mount_screw_diameter: float = 3.4
    control_panel_mount_screw_head_diameter: float = 6.5
    control_panel_mount_screw_head_depth: float = 2.4

    control_panel_mount_insert_diameter: float = 4.6
    control_panel_mount_insert_depth: float = 5.2

    # Butées arrière du portable
    rear_stop_base_width: float = 40.0
    rear_stop_base_depth: float = 28.0
    rear_stop_base_thickness: float = 5.0

    rear_stop_wall_thickness: float = 5.0
    rear_stop_wall_height: float = 22.0

    rear_stop_mount_x: float = 150.0
    rear_stop_mount_y: float = 154.0

    rear_stop_screw_diameter: float = 3.4
    rear_stop_screw_head_diameter: float = 6.5
    rear_stop_screw_head_depth: float = 2.2

    rear_stop_insert_diameter: float = 4.6
    rear_stop_insert_depth: float = 5.2

    rear_stop_boss_diameter: float = 12.0
    rear_stop_boss_height: float = 8.0

    # Butees avant necessaires lorsque le chassis est incline.
    # Elles reutilisent la geometrie et la visserie des butees arriere.
    front_stop_mount_x: float = 150.0
    front_stop_mount_y: float = -149.0

    # Clips de câbles arrière
    cable_clip_base_width: float = 28.0
    cable_clip_base_depth: float = 24.0
    cable_clip_base_thickness: float = 5.0

    cable_clip_outer_diameter: float = 18.0
    cable_clip_inner_diameter: float = 10.0
    cable_clip_ring_width: float = 10.0
    cable_clip_opening: float = 7.0

    cable_clip_mount_x: float = 205.0
    cable_clip_mount_y: float = 154.0

    cable_clip_screw_diameter: float = 3.4
    cable_clip_screw_head_diameter: float = 6.5
    cable_clip_screw_head_depth: float = 2.2

    cable_clip_insert_diameter: float = 4.6
    cable_clip_insert_depth: float = 5.2

    cable_clip_boss_diameter: float = 12.0
    cable_clip_boss_height: float = 8.0

    # Supports arrière de l’écran du portable
    screen_support_base_width: float = 34.0
    screen_support_base_depth: float = 36.0
    screen_support_base_thickness: float = 6.0

    screen_support_arm_width: float = 18.0
    screen_support_arm_thickness: float = 8.0
    screen_support_arm_length: float = 105.0

    # Inclinaison par rapport à la verticale.
    # Inclinaison locale par rapport a la verticale du chassis.
    # Avec le chassis a 12 degres, le support suit la zone ecran
    # inclinee de 22 degres vers l'arriere dans la borne.
    screen_support_tilt_angle: float = 34.0

    screen_support_contact_width: float = 30.0
    screen_support_contact_depth: float = 12.0
    screen_support_contact_height: float = 8.0

    # Capuchon souple amovible sur la surface de contact.
    screen_support_pad_clearance: float = 0.4
    screen_support_pad_wall: float = 1.0
    screen_support_pad_contact_thickness: float = 1.5
    screen_support_pad_grip_depth: float = 2.0

    screen_support_mount_x: float = 105.0
    screen_support_mount_y: float = 126.0

    screen_support_screw_diameter: float = 3.4
    screen_support_screw_head_diameter: float = 6.5
    screen_support_screw_head_depth: float = 2.4

    screen_support_insert_diameter: float = 4.6
    screen_support_insert_depth: float = 5.2

    screen_support_boss_diameter: float = 14.0
    screen_support_boss_height: float = 8.0

    # Position du portable :
    # distance entre le bord avant du châssis et le portable
    laptop_offset_front: float = 35.0

    # Dégagement minimal provisoire entre le dessus du portable
    # et la face inférieure du Control Panel.
    laptop_control_panel_clearance: float = 8.0

    # Connectique déportée en façade.
    front_io_usb_port_count: int = 2
    front_io_usb_connector: str = "USB-A"

    # ============================================================
    # Facade I/O avant
    # ============================================================

    # La facade occupe la bande libre entre le chassis incline et
    # le Control Panel. Elle est divisee en deux modules imprimables.
    front_io_panel_width: float = 475.0
    front_io_panel_height: float = 30.0
    front_io_panel_skin_thickness: float = 4.0
    front_io_panel_structure_depth: float = 12.0
    front_io_panel_split_gap: float = 0.4

    # Position dans le profil des flancs.
    front_io_panel_bottom_height: float = 175.0
    front_io_panel_front_depth: float = 0.0

    # Fixation laterale de la facade dans les flancs.
    front_io_side_mount_boss_depth: float = 12.0
    front_io_side_mount_boss_height: float = 14.0
    front_io_side_mount_screw_diameter: float = 3.4
    front_io_side_mount_screw_head_diameter: float = 6.5
    front_io_side_mount_screw_head_depth: float = 2.4
    front_io_side_mount_insert_diameter: float = 4.6
    front_io_side_mount_insert_depth: float = 5.2

    # Baie centrale et insert amovible. Le choix du connecteur USB
    # ne modifie que cet insert, jamais la facade ni les flancs.
    front_io_insert_bay_width: float = 92.0
    front_io_insert_bay_height: float = 18.0
    front_io_insert_width: float = 120.0
    front_io_insert_height: float = 26.0
    front_io_insert_thickness: float = 4.0
    front_io_insert_mount_x: float = 53.0
    front_io_insert_boss_diameter: float = 12.0
    front_io_insert_boss_depth: float = 10.0

    front_io_insert_screw_diameter: float = 3.4
    front_io_insert_screw_head_diameter: float = 6.5
    front_io_insert_screw_head_depth: float = 2.4
    front_io_insert_insert_diameter: float = 4.6
    front_io_insert_insert_depth: float = 5.2

    # Enveloppe provisoire des decoupes. Ces deux dimensions devront
    # etre remplacees par celles du connecteur USB-A retenu.
    front_io_usb_cutout_width: float = 18.0
    front_io_usb_cutout_height: float = 10.0
    front_io_usb_spacing: float = 50.0

    # ============================================================
    # Bezel amovible
    # ============================================================

    bezel_panel_width: float = 475.0
    bezel_panel_height: float = 254.0
    bezel_panel_depth: float = 10.0
    bezel_panel_split_gap: float = 0.4

    # Jeu autour de la zone visible et entre le bezel et l'ecran.
    bezel_window_clearance: float = 2.0
    bezel_screen_clearance: float = 2.0

    # Quatre fixations laterales dans les flancs.
    bezel_side_mount_offset: float = 70.0
    bezel_side_mount_boss_depth: float = 14.0
    bezel_side_mount_boss_width: float = 14.0
    bezel_side_mount_boss_height: float = 16.0

    bezel_side_mount_screw_diameter: float = 3.4
    bezel_side_mount_screw_head_diameter: float = 6.5
    bezel_side_mount_screw_head_depth: float = 2.4
    bezel_side_mount_insert_diameter: float = 4.6
    bezel_side_mount_insert_depth: float = 5.2

    # Deux plaques encastrees reunissent les demi-cadres au centre.
    bezel_joiner_length: float = 50.0
    bezel_joiner_width: float = 12.0
    bezel_joiner_thickness: float = 4.0
    bezel_joiner_hole_spacing: float = 30.0
    bezel_joiner_recess_clearance: float = 0.3

    bezel_joiner_screw_diameter: float = 3.4
    bezel_joiner_screw_head_diameter: float = 6.5
    bezel_joiner_screw_head_depth: float = 2.2
    bezel_joiner_insert_diameter: float = 4.6
    bezel_joiner_insert_depth: float = 5.2

    # Appuis TPU
    pad_diameter: float = 20.0
    pad_height: float = 3.0
    pad_pocket_depth: float = 2.0
    pad_offset_side: float = 35.0
    pad_offset_front_rear: float = 25.0

    # Guides latéraux
    guide_width: float = 8.0
    guide_height: float = 18.0
    guide_clearance: float = 1.0

    # Butée arrière
    rear_stop_width: float = 30.0
    rear_stop_height: float = 15.0
    rear_stop_thickness: float = 8.0

    # Visserie
    insert_m3_diameter: float = 4.6
    insert_m3_depth: float = 5.2
    screw_m3_clearance: float = 3.2


laptop = Laptop()
cabinet = Cabinet()
