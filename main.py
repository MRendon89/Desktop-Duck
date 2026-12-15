import sys
import os
import math
import random
import winsound
from datetime import datetime
from PyQt6.QtWidgets import (
    QApplication, QWidget, QMenu, QSystemTrayIcon, QLabel, QVBoxLayout, QPushButton
)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QPainter, QPixmap, QTransform, QCursor, QIcon

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
SOUNDS_DIR = os.path.join(BASE_DIR, "sounds")
DATA_FILE = os.path.join(BASE_DIR, "registro_huevos.txt")
NOTAS_FILE = os.path.join(BASE_DIR, "notas.txt")

os.makedirs(SOUNDS_DIR, exist_ok=True)

if not os.path.exists(NOTAS_FILE):
    with open(NOTAS_FILE, "w", encoding="utf-8") as f:
        f.write("¡Cuac! Hora de tomar agua.\n")
        f.write("Somos los dueños de tu escritorio.\n")
        f.write("¿Ya revisaste el código hoy?\n")
        f.write("Danos pan o nos llevamos tu mouse.\n")


def reproducir_sonido(tipo):
    archivo = os.path.join(SOUNDS_DIR, f"{tipo}.wav")
    if os.path.exists(archivo):
        winsound.PlaySound(archivo, winsound.SND_FILENAME | winsound.SND_ASYNC)
    else:
        try:
            if tipo == "quack_macho":
                winsound.Beep(420, 90)
            elif tipo == "quack_hembra":
                winsound.Beep(680, 90)
            elif tipo == "pop":
                winsound.Beep(900, 60)
        except Exception:
            pass


class ObjetoEscritorio(QWidget):
    def __init__(self, tipo, x, y, lista_objetos):
        super().__init__()
        self.tipo = tipo
        self.lista_objetos = lista_objetos
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint |
            Qt.WindowType.Tool
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.pixmap = QPixmap(os.path.join(ASSETS_DIR, f"{tipo}.png"))
        self.resize(self.pixmap.width(), self.pixmap.height())
        self.move(int(x), int(y))
        self.show()

        if tipo == "huella":
            QTimer.singleShot(8000, self.eliminar)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.drawPixmap(0, 0, self.pixmap)

    def mousePressEvent(self, event):
        if self.tipo in ("huevo", "bano"):
            self.eliminar()

    def eliminar(self):
        if self in self.lista_objetos:
            self.lista_objetos.remove(self)
        self.close()


class NotaPato(QWidget):
    def __init__(self, texto, x, y):
        super().__init__()
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint |
            Qt.WindowType.Tool
        )
        self.setStyleSheet("""
            QWidget {
                background-color: #FFFDE7;
                border: 2px solid #FBC02D;
                border-radius: 6px;
                font-family: 'Segoe UI', sans-serif;
                font-size: 12px;
                color: #333333;
            }
            QPushButton {
                background-color: #FBC02D;
                border: none;
                padding: 3px 8px;
                font-weight: bold;
                border-radius: 3px;
            }
        """)
        layout = QVBoxLayout(self)
        lbl = QLabel(texto)
        lbl.setWordWrap(True)
        btn = QPushButton("Cerrar nota")
        btn.clicked.connect(self.close)
        layout.addWidget(lbl)
        layout.addWidget(btn)
        self.resize(190, 95)
        self.move(int(x), int(y))
        self.show()


class DesktopDuck(QWidget):
    def __init__(self, genero="macho", x=300, y=300, manager=None):
        super().__init__()
        self.genero = genero
        self.prefix = "real" if genero == "macho" else "blanco"
        self.manager = manager
        self.direction = 1
        self.pos_x = float(x)
        self.pos_y = float(y)
        self.speed_x = random.choice([-2.5, 2.5])
        self.speed_y = random.choice([-1.5, 1.5])

        self.estado = "caminar"
        self.estado_timer = 0
        self.anim_counter = 0
        self.frame_idx = 0
        self.nota_actual = None

        self.sprites = {
            "walk1": QPixmap(os.path.join(ASSETS_DIR, f"{self.prefix}_walk1.png")),
            "walk2": QPixmap(os.path.join(ASSETS_DIR, f"{self.prefix}_walk2.png")),
            "flap":  QPixmap(os.path.join(ASSETS_DIR, f"{self.prefix}_flap.png")),
            "bob":   QPixmap(os.path.join(ASSETS_DIR, f"{self.prefix}_bob.png")),
            "charge": QPixmap(os.path.join(ASSETS_DIR, "real_charge.png")) if genero == "macho" else QPixmap(os.path.join(ASSETS_DIR, "blanco_walk1.png"))
        }

        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint |
            Qt.WindowType.Tool
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.resize(96, 96)
        self.move(int(self.pos_x), int(self.pos_y))

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.tick)
        self.timer.start(40)

        self.ai_timer = QTimer(self)
        self.ai_timer.timeout.connect(self.decidir_accion)
        self.ai_timer.start(random.randint(3000, 5000))

    def decidir_accion(self):
        if self.estado in ("robar_mouse", "traer_nota", "embestida"):
            return

        dado = random.randint(1, 100)

        if dado <= 15:
            self.estado = "aletear"
            self.estado_timer = 35
            self.speed_x = 0
            self.speed_y = 0
            reproducir_sonido("aleteo")

        elif dado <= 30:
            self.estado = "cabeceo"
            self.estado_timer = 45
            self.speed_x = 0
            self.speed_y = 0
            reproducir_sonido("quack_macho" if self.genero == "macho" else "quack_hembra")

        elif dado <= 40:
            if self.manager:
                self.manager.crear_objeto("bano", self.pos_x + 25, self.pos_y + 65)
                reproducir_sonido("pop")

        elif dado <= 55 and self.genero == "macho":
            self.estado = "embestida"
            self.estado_timer = 50
            dir_x = random.choice([-1, 1])
            self.direction = dir_x
            self.speed_x = dir_x * 9.5
            self.speed_y = random.uniform(-2.0, 2.0)
            reproducir_sonido("quack_macho")

        elif dado <= 63:
            self.iniciar_traer_nota()

        elif dado <= 80 and self.manager:
            pareja = self.manager.obtener_pareja(self)
            if pareja:
                dx = pareja.pos_x - self.pos_x
                dy = pareja.pos_y - self.pos_y
                dist = math.hypot(dx, dy)
                if dist > 120:
                    self.estado = "caminar"
                    self.speed_x = (dx / dist) * 3.5
                    self.speed_y = (dy / dist) * 3.5
                    self.direction = 1 if self.speed_x >= 0 else -1
                    return

        else:
            self.estado = "caminar"
            self.speed_x = random.choice([-3.5, -2.0, 0, 2.0, 3.5])
            self.speed_y = random.choice([-2.0, -1.0, 0, 1.0, 2.0])
            if self.speed_x > 0:
                self.direction = 1
            elif self.speed_x < 0:
                self.direction = -1

    def iniciar_traer_nota(self):
        screen = QApplication.primaryScreen().geometry()
        self.estado = "traer_nota"
        self.estado_timer = 90
        self.pos_x = 5 if random.choice([True, False]) else screen.width() - 100
        self.direction = 1 if self.pos_x < 50 else -1
        self.speed_x = self.direction * 3.0
        self.speed_y = 0

        with open(NOTAS_FILE, "r", encoding="utf-8") as f:
            lineas = [l.strip() for l in f if l.strip()]
        texto = random.choice(lineas) if lineas else "¡Cuac!"
        self.nota_actual = NotaPato(texto, self.pos_x, self.pos_y - 40)

    def tick(self):
        screen = QApplication.primaryScreen().geometry()
        self.anim_counter += 1

        if self.estado == "caminar" and self.manager and random.randint(1, 30) == 1:
            pareja = self.manager.obtener_pareja(self)
            if pareja and pareja.estado == "caminar":
                dist = math.hypot(pareja.pos_x - self.pos_x, pareja.pos_y - self.pos_y)
                if dist < 85:
                    self.iniciar_platica(pareja)
                    pareja.iniciar_platica(self)

        if self.estado in ("caminar", "embestida") and random.randint(1, 25) == 1:
            cursor_pos = QCursor.pos()
            dist_mouse = math.hypot(cursor_pos.x() - (self.pos_x + 48), cursor_pos.y() - (self.pos_y + 48))
            if dist_mouse < 55:
                self.estado = "robar_mouse"
                self.estado_timer = 65
                self.speed_x = random.choice([-6, 6])
                self.speed_y = random.choice([-4, 4])
                self.direction = 1 if self.speed_x > 0 else -1
                reproducir_sonido("quack_macho" if self.genero == "macho" else "quack_hembra")

        if self.estado in ("aletear", "cabeceo", "platicar"):
            self.estado_timer -= 1
            if self.estado_timer <= 0:
                self.estado = "caminar"
                self.decidir_accion()

        elif self.estado == "embestida":
            self.pos_x += self.speed_x
            self.pos_y += self.speed_y
            self.estado_timer -= 1
            if self.estado_timer <= 0:
                self.estado = "caminar"
                self.speed_x = self.direction * 2.5

        elif self.estado == "robar_mouse":
            self.pos_x += self.speed_x
            self.pos_y += self.speed_y
            pico_x = int(self.pos_x + (85 if self.direction == 1 else 10))
            pico_y = int(self.pos_y + 35)
            QCursor.setPos(pico_x, pico_y)
            self.estado_timer -= 1
            if self.estado_timer <= 0:
                self.estado = "caminar"
        elif self.estado == "traer_nota":
            self.pos_x += self.speed_x
            if self.nota_actual and self.nota_actual.isVisible():
                self.nota_actual.move(int(self.pos_x - 40), int(self.pos_y - 60))
            self.estado_timer -= 1
            if self.estado_timer <= 0:
                self.estado = "caminar"
                if self.nota_actual:
                    self.nota_actual.close()
                    self.nota_actual = None
        else:
            self.pos_x += self.speed_x
            self.pos_y += self.speed_y
            if (
                (self.speed_x != 0 or self.speed_y != 0)
                and random.randint(1, 45) == 1
                and self.manager
            ):
                self.manager.crear_objeto("huella", self.pos_x + 35, self.pos_y + 75)

        if self.pos_x <= 0:
            self.pos_x = 0
            self.speed_x = abs(self.speed_x)
            self.direction = 1
        elif self.pos_x >= screen.width() - self.width():
            self.pos_x = screen.width() - self.width()
            self.speed_x = -abs(self.speed_x)
            self.direction = -1

        if self.pos_y <= 0:
            self.pos_y = 0
            self.speed_y = abs(self.speed_y)
        elif self.pos_y >= screen.height() - self.height():
            self.pos_y = screen.height() - self.height()
            self.speed_y = -abs(self.speed_y)

        if self.anim_counter % 5 == 0:
            self.frame_idx = 1 - self.frame_idx
        self.move(int(self.pos_x), int(self.pos_y))
        self.update()

    def iniciar_platica(self, pareja):
        self.estado = "platicar"
        self.estado_timer = 60
        self.speed_x = 0
        self.speed_y = 0
        self.direction = 1 if pareja.pos_x > self.pos_x else -1
        reproducir_sonido("quack_macho" if self.genero == "macho" else "quack_hembra")

    def paintEvent(self, event):
        painter = QPainter(self)
        if self.estado == "embestida":
            pixmap = self.sprites["charge"]
        elif self.estado == "aletear":
            pixmap = self.sprites["flap"] if self.frame_idx == 0 else self.sprites["walk1"]
        elif self.estado in ("cabeceo", "platicar"):
            pixmap = self.sprites["bob"] if self.frame_idx == 0 else self.sprites["walk1"]
        elif self.speed_x != 0 or self.speed_y != 0:
            pixmap = self.sprites["walk1"] if self.frame_idx == 0 else self.sprites["walk2"]
        else:
            pixmap = self.sprites["walk1"]

        if self.direction == -1:
            pixmap = pixmap.transformed(QTransform().scale(-1, 1))
        painter.drawPixmap(0, 0, pixmap)

    def contextMenuEvent(self, event):
        menu = QMenu(self)
        act_aleteo = menu.addAction("Hacer aletear")
        act_cabeza = menu.addAction("Subir/bajar cabeza")
        act_bano = menu.addAction("Hacer del baño ahora")
        if self.genero == "hembra":
            act_huevo = menu.addAction("Poner huevo ahora")
        else:
            act_huevo = menu.addAction("Modo salvaje (correr)")
        menu.addSeparator()
        act_cerrar = menu.addAction("Quitar este pato")

        action = menu.exec(self.mapToGlobal(event.pos()))
        if action == act_aleteo:
            self.estado = "aletear"
            self.estado_timer = 35
        elif action == act_cabeza:
            self.estado = "cabeceo"
            self.estado_timer = 45
        elif action == act_bano and self.manager:
            self.manager.crear_objeto("bano", self.pos_x + 25, self.pos_y + 65)
        elif action == act_huevo:
            if self.genero == "hembra" and self.manager:
                self.manager.poner_huevo(self)
            elif self.genero == "macho":
                self.estado = "embestida"
                self.estado_timer = 50
                self.speed_x = self.direction * 9.5
        elif action == act_cerrar:
            if self.manager and self in self.manager.patos:
                self.manager.patos.remove(self)
            self.close()


class DuckManager:
    def __init__(self, app):
        self.app = app
        self.patos = []
        self.objetos = []
        self.agregar_pato("macho", 250, 300)
        self.agregar_pato("hembra", 450, 350)
        self.verificar_huevo_diario()

        self.tray = QSystemTrayIcon(self.app)
        icono_path = os.path.join(ASSETS_DIR, "real_walk1.png")
        self.tray.setIcon(QIcon(icono_path))
        self.tray.setToolTip("Desktop Duck - Pareja de Patos")
        tray_menu = QMenu()
        tray_menu.addAction(
            "Agregar Pato Real (Macho)",
            lambda: self.agregar_pato("macho", 300, 300),
        )
        tray_menu.addAction(
            "Agregar Pato Blanco (Hembra)",
            lambda: self.agregar_pato("hembra", 350, 350),
        )
        tray_menu.addSeparator()
        tray_menu.addAction("Limpiar huevos, baño y huellas", self.limpiar_objetos)
        tray_menu.addSeparator()
        tray_menu.addAction("Cerrar todos los patos", self.app.quit)
        self.tray.setContextMenu(tray_menu)
        self.tray.show()

    def agregar_pato(self, genero, x, y):
        pato = DesktopDuck(genero=genero, x=x, y=y, manager=self)
        pato.show()
        self.patos.append(pato)

    def obtener_pareja(self, pato_actual):
        for pato in self.patos:
            if pato is not pato_actual and pato.genero != pato_actual.genero:
                return pato
        return None

    def crear_objeto(self, tipo, x, y):
        objeto = ObjetoEscritorio(tipo, x, y, self.objetos)
        self.objetos.append(objeto)

    def limpiar_objetos(self):
        for objeto in list(self.objetos):
            objeto.eliminar()

    def poner_huevo(self, hembra):
        self.crear_objeto("huevo", hembra.pos_x + 15, hembra.pos_y + 60)
        reproducir_sonido("pop")

    def verificar_huevo_diario(self):
        hoy = datetime.now().strftime("%Y-%m-%d")
        ultima_fecha = ""
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r", encoding="utf-8") as archivo:
                ultima_fecha = archivo.read().strip()

        if ultima_fecha != hoy:
            QTimer.singleShot(6000, self.ejecutar_puesta_diaria)

    def ejecutar_puesta_diaria(self):
        for pato in self.patos:
            if pato.genero == "hembra":
                self.poner_huevo(pato)
                with open(DATA_FILE, "w", encoding="utf-8") as archivo:
                    archivo.write(datetime.now().strftime("%Y-%m-%d"))
                return


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    manager = DuckManager(app)
    sys.exit(app.exec())
