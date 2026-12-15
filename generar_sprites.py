import os
from PyQt6.QtGui import QImage, QColor
from PyQt6.QtCore import Qt

base_dir = os.path.dirname(os.path.abspath(__file__))
assets_dir = os.path.join(base_dir, "assets")
os.makedirs(assets_dir, exist_ok=True)

PALETA_COMUN = {
    ".": None,
    "K": "#1A1A1A",      # Contorno
    "E": "#000000",      # Ojo
    "W": "#FFFFFF",      # Blanco puro / brillo
    "F": "#FF8F00",      # Patas base
    "f": "#E65100",      # Patas sombra
    "D": "#5D4037",      # Café oscuro (baño)
    "d": "#8D6E63",      # Café claro
    "Y": "#FFF9C4",      # Crema huevo
}

PALETA_REAL = {
    **PALETA_COMUN,
    "G": "#1B5E20", "g": "#2E7D32",
    "B": "#FBC02D", "b": "#F57F17",
    "C": "#6D4C41", "c": "#4E342E",
    "S": "#B0BEC5", "s": "#78909C",
    "U": "#1565C0", "u": "#0D47A1",
}

PALETA_BLANCO = {
    **PALETA_COMUN,
    "G": "#FFFFFF", "g": "#F5F5F5",
    "B": "#FFA000", "b": "#EF6C00",
    "C": "#FFFFFF", "c": "#ECEFF1",
    "S": "#FFFFFF", "s": "#CFD8DC",
    "U": "#ECEFF1", "u": "#B0BEC5",
}

# 1. Caminar cuadro 1
WALK_1 = [
    "..............KKKK......",
    ".............KggggK.....",
    "............KgGGGGgK....",
    "............KgGWEGGKKKK.",
    "............KgGGGGGBBBbK",
    ".............KGGGGKbbbbK",
    "..............KWWK.KKKK.",
    "..............KCCK......",
    "...KK........KCCCCK.....",
    "..KssKK....KKCCCCCCK....",
    ".KsSSSSKKKKSSSSSSSSCK...",
    "KsSSSSSSWuuuuWSSSSSSCK..",
    "KssssssSWUUUUWSSSSSSCK..",
    ".KssssssWuuuuWSSSSCCK...",
    "..KssssssWWWWSSSSCCK....",
    "...KssssssssssssCCK.....",
    "....KKssssssssKKK.......",
    "......KKKKKKKK..........",
    "........KfK.KFK.........",
    "........KfK.KFK.........",
    ".......KffK.KFFK........",
    "............KFFFK.......",
    "........................",
    "........................",
]

# 2. Caminar cuadro 2
WALK_2 = [
    "........................",
    "..............KKKK......",
    ".............KggggK.....",
    "............KgGGGGgK....",
    "............KgGWEGGKKKK.",
    "............KgGGGGGBBBbK",
    ".............KGGGGKbbbbK",
    "..............KWWK.KKKK.",
    "..............KCCK......",
    "...KK........KCCCCK.....",
    "..KssKK....KKCCCCCCK....",
    ".KsSSSSKKKKSSSSSSSSCK...",
    "KsSSSSSSWuuuuWSSSSSSCK..",
    "KssssssSWUUUUWSSSSSSCK..",
    ".KssssssWuuuuWSSSSCCK...",
    "..KssssssWWWWSSSSCCK....",
    "...KssssssssssssCCK.....",
    "....KKssssssssKKK.......",
    "......KKKKKKKK..........",
    "........KFK.KfK.........",
    "........KFK.KfK.........",
    ".......KFFK.KffK........",
    ".......KFFFK............",
    "........................",
]

# 3. Aleteo (Alas levantadas)
FLAP = [
    ".....KKKK.....KKKK......",
    "....KssssK...KggggK.....",
    "...KsSSSSsK.KgGGGGgK....",
    "..KsSUUUUSsKKgGWEGGKKKK.",
    "..KsSUUUUSsKKgGGGGGBBBbK",
    "...KsWWWWsK..KGGGGKbbbbK",
    "....KKKKKK....KWWK.KKKK.",
    "..............KCCK......",
    "...KK........KCCCCK.....",
    "..KssKK....KKCCCCCCK....",
    ".KsSSSSKKKKSSSSSSSSCK...",
    "KsSSSSSSSSSSSSSSSSSSCK..",
    "KssssssssSSSSSSSSSSSCK..",
    ".KssssssssssssssssCCK...",
    "..KssssssssssssssCCK....",
    "...KssssssssssssCCK.....",
    "....KKssssssssKKK.......",
    "......KKKKKKKK..........",
    "........KFK.KFK.........",
    "........KFK.KFK.........",
    ".......KFFK.KFFK........",
    "........................",
    "........................",
    "........................",
]

# 4. Correr con cabeza inclinada hacia adelante (Modo salvaje)
CHARGE = [
    "........................",
    "........................",
    "........................",
    "........................",
    "................KKKK....",
    "...............KggggK...",
    "...KK.........KgGGGGgK..",
    "..KssKK......KgGWEGGKKKK",
    ".KsSSSSKKKKKKKgGGGGGBBBb",
    "KsSSSSSSWuuuuWKGGGGKbbbb",
    "KssssssSWUUUUWKWWK.KKKK.",
    ".KssssssWuuuuWKCCK......",
    "..KssssssWWWWKCCCCK.....",
    "...KsssssssssCCCCCK.....",
    "....KKssssssssKKK.......",
    "......KKKKKKKK..........",
    "......KFK.....KFK.......",
    ".....KFFK......KFFK.....",
    "....KFFFK.......KFFFK...",
    "........................",
    "........................",
    "........................",
    "........................",
    "........................",
]

# 5. Cabeza agachada (Para el movimiento de subir/bajar cabeza)
HEAD_BOB = [
    "........................",
    "........................",
    "........................",
    "..............KKKK......",
    ".............KggggK.....",
    "............KgGGGGgK....",
    "............KgGWEGGKKKK.",
    "............KgGGGGGBBBbK",
    "...KK........KGGGGKbbbbK",
    "..KssKK....KKKWWKCCKKKK.",
    ".KsSSSSKKKKSSSSSSSSCK...",
    "KsSSSSSSWuuuuWSSSSSSCK..",
    "KssssssSWUUUUWSSSSSSCK..",
    ".KssssssWuuuuWSSSSCCK...",
    "..KssssssWWWWSSSSCCK....",
    "...KssssssssssssCCK.....",
    "....KKssssssssKKK.......",
    "......KKKKKKKK..........",
    "........KFK.KFK.........",
    "........KFK.KFK.........",
    ".......KFFK.KFFK........",
    "........................",
    "........................",
    "........................",
]

# Objetos extra (16x16)
HUEVO = [
    "......KKKK......",
    ".....KWWWWK.....",
    "....KWWYYWWK....",
    "...KWWYYYYWWK...",
    "...KWYYYYYYWK...",
    "..KWYYYYYYYYWK..",
    "..KWYYYYYYYYWK..",
    "..KWYYYYYYYYWK..",
    "..KWYYYYYYYYWK..",
    "...KWYYYYYYWK...",
    "...KWYYYYYYWK...",
    "....KYYYYYYK....",
    ".....KKKKKK.....",
    "................",
    "................",
    "................",
]

BANO = [
    "................",
    ".......KK.......",
    "......KddK......",
    ".....KddddK.....",
    "....KKDDDDKK....",
    "...KddddddddK...",
    "..KDDDDDDDDDDK..",
    "..KddddddddddK..",
    "...KKKKKKKKKK...",
    "................",
    "................",
    "................",
    "................",
    "................",
    "................",
    "................",
]

HUELLA = [
    "................",
    "....FF....FF....",
    "....FFF..FFF....",
    ".....FFFFFF.....",
    "......FFFF......",
    ".......FF.......",
    "................",
    "................",
    "................",
    "................",
    "................",
    "................",
    "................",
    "................",
    "................",
    "................",
]

def crear_sprite(matriz, paleta, nombre_archivo, escala=4):
    alto = len(matriz)
    ancho = len(matriz[0])
    img = QImage(ancho, alto, QImage.Format.Format_ARGB32)
    img.fill(Qt.GlobalColor.transparent)

    for y, fila in enumerate(matriz):
        for x, simbolo in enumerate(fila):
            color_hex = paleta.get(simbolo)
            if color_hex:
                img.setPixelColor(x, y, QColor(color_hex))

    img_escalada = img.scaled(
        ancho * escala, alto * escala,
        Qt.AspectRatioMode.KeepAspectRatio,
        Qt.TransformationMode.FastTransformation
    )
    ruta = os.path.join(assets_dir, nombre_archivo)
    img_escalada.save(ruta, "PNG")
    print(f"Generado: {nombre_archivo}")

if __name__ == "__main__":
    # Sprites Pato Real (Macho)
    crear_sprite(WALK_1, PALETA_REAL, "real_walk1.png", 4)
    crear_sprite(WALK_2, PALETA_REAL, "real_walk2.png", 4)
    crear_sprite(FLAP, PALETA_REAL, "real_flap.png", 4)
    crear_sprite(CHARGE, PALETA_REAL, "real_charge.png", 4)
    crear_sprite(HEAD_BOB, PALETA_REAL, "real_bob.png", 4)

    # Sprites Pato Blanco (Hembra)
    crear_sprite(WALK_1, PALETA_BLANCO, "blanco_walk1.png", 4)
    crear_sprite(WALK_2, PALETA_BLANCO, "blanco_walk2.png", 4)
    crear_sprite(FLAP, PALETA_BLANCO, "blanco_flap.png", 4)
    crear_sprite(HEAD_BOB, PALETA_BLANCO, "blanco_bob.png", 4)

    # Objetos del entorno
    crear_sprite(HUEVO, PALETA_COMUN, "huevo.png", 3)
    crear_sprite(BANO, PALETA_COMUN, "bano.png", 3)
    crear_sprite(HUELLA, PALETA_COMUN, "huella.png", 2)
    print("¡Todos los sprites fueron generados con éxito!")
