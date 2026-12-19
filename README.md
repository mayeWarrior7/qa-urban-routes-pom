# qa-urban-routes-pom

Archivos de práctica para el capítulo 9.4 «Organizing Tests with the Page Object Model».

## Cómo empezar

1. Clona el repositorio y abre la carpeta `practice` en PyCharm.
2. En la terminal de PyCharm (dentro de `practice`), instala las dependencias: `python -m pip install -r requirements.txt`
3. En la lección, pulsa **Iniciar** en la sección **Servidor** y copia la «Dirección del servidor». En cada archivo de prueba, reemplaza `"SERVER URL"` por esa dirección completa. Ya termina en `?lng=es`: no lo borres, abre Urban Routes en español.
4. Ejecuta las pruebas desde la carpeta `practice`, por ejemplo: `python -m pytest test_starting_address.py -q`

## Contenido de `practice`

| Archivo | Lección | Para qué sirve |
| --- | --- | --- |
| `urban_routes_page.py` | 9.4.2–9.4.4 | Clase de página `UrbanRoutesPage`. La irás ampliando en las lecciones. |
| `test_starting_address.py` | 9.4.2 | Ejemplo resuelto. |
| `test_destination_address.py` | 9.4.2 | Tarea 1: complétalo. |
| `test_to_label_for.py` | 9.4.2 | Comprueba tu método `get_to_label_for()` (tarea 2). |
| `test_camping_step.py` | 9.4.3 | Comprueba tu paso `choose_camping_car()`. |
| `test_return_route_addresses.py` | 9.4.3 | Ejemplo para refactorizar con `enter_locations()`. |
| `test_camping_refactor.py` | 9.4.3 | Tarea 2: refactorízalo con `choose_camping_car()`. |
| `requirements.txt` | — | Dependencias: Selenium y pytest. |

Durante las lecciones también crearás en esta carpeta `test_logo_alt.py` y `test_camping_car_name.py` (9.4.2), y tus archivos de práctica de 9.4.4, como `test_address_fields.py` y `test_bike_option.py`.
