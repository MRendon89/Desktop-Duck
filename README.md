# Desktop-Duck
app de mis mascotas para recordarlas durante el trabajo

## En Windows

Abre `Abrir_Patos.bat` para ejecutar la versión de escritorio. Ese archivo
`.bat` solo funciona en Windows.

## En un celular

La versión para celular se abre en el navegador desde `index.html`; no necesita
Python instalado en el teléfono. Para probarla en la misma red Wi-Fi:

1. En la computadora, abre una terminal en esta carpeta y ejecuta:

   ```powershell
   python -m http.server 8000 --bind 0.0.0.0
   ```

2. Busca la dirección IPv4 de la computadora con `ipconfig`.
3. En el celular conectado a la misma Wi-Fi, abre `http://DIRECCION-IP:8000`.

Para acceder desde cualquier red, el workflow
`.github/workflows/pages.yml` publica la versión móvil en GitHub Pages usando
HTTPS. En GitHub, abre **Settings → Pages** y elige **GitHub Actions** como
fuente de publicación. El sitio quedará disponible en
`https://MRendon89.github.io/Desktop-Duck/`.
