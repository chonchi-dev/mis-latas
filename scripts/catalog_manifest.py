# -*- coding: utf-8 -*-
"""
Manifiesto maestro de la colección de latas y botellines.
Cada entrada incluye:
- id: lata-001 .. lata-NNN
- grid_pos: columna-fila en la cama (C01-R1 .. C25-R6)
- src: fichero JPEG limpio en _work_heic/raw/
- box: [x1_pct, y1_pct, x2_pct, y2_pct] en porcentaje (0..100) sobre src
- rotate_deg: rotación opcional en grados (antihorario si positiva)
- bed_pts: lista de (x_pct, y_pct) en IMG_4934.jpg para verificación visual de cobertura
- metadatos de coleccionista en español
"""

from __future__ import annotations

ITEMS: list[dict] = [
    # ─────────────────────────── C01 (izquierda) ───────────────────────────
    {
        "id": "lata-001", "grid_pos": "C01-R1", "src": "IMG_4942.jpg", "box": [16.0, 8.2, 29.5, 25.0],
        "bed_pts": [(21.2, 50.0)], "brand": "Coca-Cola", "name": "Coca-Cola × Star Wars (Princesa Leia)",
        "variant": "Sabor Original", "edition": "Star Wars", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España / EU (ES)",
        "colors": ["rojo", "negro"], "quantity": 1,
        "distinguishing_details": "Silueta oscura de perfil de la Princesa Leia (moño lateral característico) sobre fondo rojo. Distinta de Yoda, Kylo Ren, Darth Vader, Darth Maul y Chewbacca."
    },
    {
        "id": "lata-002", "grid_pos": "C01-R2", "src": "IMG_4942.jpg", "box": [11.0, 21.8, 26.0, 46.5],
        "bed_pts": [(18.5, 56.0)], "brand": "Fanta", "name": "Fanta Halloween (Vampiro verde / Chucky)",
        "variant": "Edición Halloween", "edition": "Halloween", "format_type": "lata",
        "container": "Lata sleek/alta", "volume_ml": 330, "country_lang": "Europa (EN)",
        "colors": ["negro", "verde", "azul"], "quantity": 1,
        "distinguishing_details": "Lata sleek/alta negra y verde neón con ilustración de chico estilo vampiro/pálido de pelo verde. Distinta de las ediciones Beetlejuice."
    },
    {
        "id": "lata-003", "grid_pos": "C01-R3", "src": "IMG_4942.jpg", "box": [9.5, 44.5, 22.0, 66.5],
        "bed_pts": [(16.0, 63.0)], "brand": "Advens", "name": "Advens — Security for the greater good",
        "variant": "Promocional", "edition": "Promocional", "format_type": "lata",
        "container": "Lata slim (250 ml)", "volume_ml": 250, "country_lang": "Internacional (EN)",
        "colors": ["negro", "blanco"], "quantity": 1,
        "distinguishing_details": "Lata promocional negra y blanca vertical con el texto 'Advens · Security for the greater good'."
    },

    # ─────────────────────────── C02 ───────────────────────────
    {
        "id": "lata-004", "grid_pos": "C02-R1", "src": "IMG_4942.jpg", "box": [28.0, 9.0, 40.5, 25.0],
        "bed_pts": [(24.0, 49.5)], "brand": "Coca-Cola", "name": "Coca-Cola × Star Wars (Yoda)",
        "variant": "Sabor Original", "edition": "Star Wars", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España / EU (ES)",
        "colors": ["rojo", "negro"], "quantity": 1,
        "distinguishing_details": "Retrato de Yoda en tono rojo y sombra negra. Serie Star Wars."
    },
    {
        "id": "lata-005", "grid_pos": "C02-R2", "src": "IMG_4942.jpg", "box": [25.0, 23.0, 38.0, 38.5],
        "bed_pts": [(22.0, 54.0)], "brand": "Fanta", "name": "Fanta Lichi (China 芬达)",
        "variant": "Lichi", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "China (中文)",
        "colors": ["rojo", "azul", "blanco"], "quantity": 1,
        "distinguishing_details": "Logo chino 芬达 en azul/blanco sobre fondo rojo con fruta lichi abierta (interior blanco y cáscara rosa). No confundir con Fanta Fresa Tailandia ni Vietnam."
    },
    {
        "id": "lata-006", "grid_pos": "C02-R3", "src": "IMG_4942.jpg", "box": [24.2, 36.2, 37.5, 56.5],
        "bed_pts": [(20.5, 59.5)], "brand": "Coca-Cola", "name": "Coca-Cola Zero Azúcar (Logo vertical)",
        "variant": "Zero Azúcar", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["rojo", "blanco"], "quantity": 1,
        "distinguishing_details": "Lata roja con logotipo 'Coca-Cola' blanco y texto 'zero azúcar' en vertical."
    },
    {
        "id": "lata-007", "grid_pos": "C02-R4", "src": "IMG_4942.jpg", "box": [23.0, 59.2, 36.2, 85.5],
        "bed_pts": [(17.5, 67.0)], "brand": "Fanta", "name": "Fanta Fresa (Tailandia แฟนต้า · Sleek)",
        "variant": "Fresa / Strawberry", "edition": "Estándar", "format_type": "lata",
        "container": "Lata sleek/alta", "volume_ml": 325, "country_lang": "Tailandia (ไทย)",
        "colors": ["rojo", "azul", "blanco"], "quantity": 1,
        "distinguishing_details": "Tipografía tailandesa แฟนต้า (กลิ่นสตรอเบอร์รี่) en lata alta/slim roja. Distinta de la Fanta Fresa Vietnam (letras latinas) y de las latas Fanta Strawberry EE. UU. (355 ml)."
    },
    {
        "id": "lata-008", "grid_pos": "C02-R5", "src": "IMG_4943.jpg", "box": [25.0, 62.2, 40.5, 85.5],
        "bed_pts": [(14.5, 74.5)], "brand": "Coca-Cola", "name": "Coca-Cola Dorada — Copa del Mundo / Campeones",
        "variant": "Sabor Original", "edition": "FIFA World Cup", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["dorado", "negro"], "quantity": 1,
        "distinguishing_details": "Lata dorada metálica conmemorativa con trofeo/texto vertical dorado y logo 'CAMPEONES'."
    },

    # ─────────────────────────── C03 ───────────────────────────
    {
        "id": "lata-009", "grid_pos": "C03-R1", "src": "IMG_4942.jpg", "box": [39.5, 7.0, 51.0, 26.5],
        "bed_pts": [(26.5, 49.0)], "brand": "Fanta", "name": "Fanta Melocotón (China 芬达)",
        "variant": "Melocotón / Peach", "edition": "Estándar", "format_type": "lata",
        "container": "Lata sleek/alta", "volume_ml": 330, "country_lang": "China (中文)",
        "colors": ["rosa", "rojo", "azul"], "quantity": 1,
        "distinguishing_details": "Lata alta rosa/roja con logo chino 芬达 y melocotón amarillo/rosa (水蜜桃味汽水 · 330ml). Distinta de Fanta Peach EE. UU. (355 ml) y Fanta Melocotón/Albaricoque española."
    },
    {
        "id": "lata-010", "grid_pos": "C03-R2", "src": "IMG_4942.jpg", "box": [38.5, 24.0, 50.2, 41.0],
        "bed_pts": [(25.0, 53.5)], "brand": "Coca-Cola", "name": "Coca-Cola × Star Wars (Kylo Ren)",
        "variant": "Sabor Original", "edition": "Star Wars", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España / EU (ES)",
        "colors": ["rojo", "negro"], "quantity": 1,
        "distinguishing_details": "Casco/capucha de Kylo Ren en tono oscuro sobre rojo. Serie Star Wars."
    },
    {
        "id": "lata-011", "grid_pos": "C03-R3", "src": "IMG_4942.jpg", "box": [37.0, 39.0, 50.2, 58.2],
        "bed_pts": [(23.5, 58.5)], "brand": "Coca-Cola", "name": "Coca-Cola × Star Wars (Darth Vader)",
        "variant": "Sabor Original", "edition": "Star Wars", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España / EU (ES)",
        "colors": ["rojo", "negro"], "quantity": 1,
        "distinguishing_details": "Casco frontal de Darth Vader sobre rojo/negro. Serie Star Wars."
    },
    {
        "id": "lata-012", "grid_pos": "C03-R4", "src": "IMG_4942.jpg", "box": [35.5, 59.5, 49.0, 85.8],
        "bed_pts": [(20.0, 67.0)], "brand": "Fanta", "name": "Fanta Fresa (Vietnam · hương dâu)",
        "variant": "Fresa / Strawberry", "edition": "Estándar", "format_type": "lata",
        "container": "Lata sleek/alta", "volume_ml": 320, "country_lang": "Vietnam (VI)",
        "colors": ["rojo", "azul", "blanco"], "quantity": 1,
        "distinguishing_details": "Lata alta/slim roja con letras latinas 'FANTA' y subtítulo vietnamita 'hương dâu'. Distinta de la Fanta Fresa Tailandia (alfabeto tailandés) y la EE. UU."
    },
    {
        "id": "lata-013", "grid_pos": "C03-R5", "src": "IMG_4943.jpg", "box": [40.0, 61.5, 56.5, 84.5],
        "bed_pts": [(17.5, 74.5)], "brand": "Coca-Cola", "name": "Coca-Cola FIFA World Cup — ECU (Ecuador)",
        "variant": "Zero Azúcar Zero Cafeína", "edition": "FIFA World Cup", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["amarillo", "azul", "rojo"], "quantity": 1,
        "distinguishing_details": "Diseño geométrico azul/amarillo/rojo con siglas 'ECU' arriba y etiqueta 'ZERO CAFEÍNA' abajo. Colección selecciones FIFA."
    },

    # ─────────────────────────── C04 ───────────────────────────
    {
        "id": "lata-014", "grid_pos": "C04-R1", "src": "IMG_4942.jpg", "box": [50.0, 7.0, 61.5, 22.0],
        "bed_pts": [(29.0, 48.5)], "brand": "Coca-Cola", "name": "Coca-Cola FIFA World Cup (Franjas azul y rojo · Zero)",
        "variant": "Zero Azúcar", "edition": "FIFA World Cup", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "Internacional (ES/EN)",
        "colors": ["azul", "rojo", "negro"], "quantity": 1,
        "distinguishing_details": "Lata FIFA diagonal azul con franjas finas rojas y texto 'Zero Calorías' en lateral."
    },
    {
        "id": "lata-015", "grid_pos": "C04-R2", "src": "IMG_4942.jpg", "box": [49.8, 19.0, 62.5, 36.2],
        "bed_pts": [(27.8, 53.0)], "brand": "Coca-Cola", "name": "Coca-Cola × Star Wars (Darth Maul)",
        "variant": "Sabor Original", "edition": "Star Wars", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España / EU (ES)",
        "colors": ["rojo", "negro"], "quantity": 1,
        "distinguishing_details": "Rostro pintado en rojo/negro de Darth Maul. Serie Star Wars."
    },
    {
        "id": "lata-016", "grid_pos": "C04-R3", "src": "IMG_4942.jpg", "box": [50.0, 34.2, 64.0, 54.0],
        "bed_pts": [(26.2, 58.0)], "brand": "Coca-Cola", "name": "Coca-Cola × Labubu / Pop Mart (China · Pose saludo)",
        "variant": "Sabor Original", "edition": "Labubu / Pop Mart", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "China (中文)",
        "colors": ["rojo", "blanco"], "quantity": 1,
        "distinguishing_details": "Logo chino 可口可乐 y muñeco Labubu gris/marrón de frente con mano levantada. Hay otras 2 variantes FIFA de Labubu abajo (C04-R5 y C05-R5)."
    },
    {
        "id": "lata-017", "grid_pos": "C04-R4", "src": "IMG_4942.jpg", "box": [49.0, 59.0, 61.5, 85.0],
        "bed_pts": [(23.0, 66.5)], "brand": "Fanta", "name": "Fanta Manzana Verde (China 芬达 苹果味)",
        "variant": "Manzana Verde", "edition": "Estándar", "format_type": "lata",
        "container": "Lata sleek/alta", "volume_ml": 330, "country_lang": "China (中文)",
        "colors": ["verde", "azul", "blanco"], "quantity": 1,
        "distinguishing_details": "Lata alta verde brillante con logo chino 芬达 y rodaja de manzana verde (苹果味汽水 · 330ml). Distinta de Fanta Green Apple EE. UU. (355 ml)."
    },
    {
        "id": "lata-018", "grid_pos": "C04-R5", "src": "IMG_4943.jpg", "box": [54.5, 61.0, 71.5, 83.0],
        "bed_pts": [(21.0, 74.0)], "brand": "Coca-Cola", "name": "Coca-Cola × Labubu FIFA (Pose camiseta blanca)",
        "variant": "Sabor Original", "edition": "Labubu / Pop Mart", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "China (中文)",
        "colors": ["rojo", "blanco"], "quantity": 1,
        "distinguishing_details": "Edición oficial FIFA World Cup en chino (可口可乐) con Labubu llevando camiseta amarilla/blanca. Ojo: comparar pose con C04-R3 y C05-R5."
    },

    # ─────────────────────────── C05 ───────────────────────────
    {
        "id": "lata-019", "grid_pos": "C05-R1", "src": "IMG_4942.jpg", "box": [61.5, 4.0, 74.0, 25.0],
        "bed_pts": [(31.5, 48.0)], "brand": "Coca-Cola", "name": "Coca-Cola Supercans (Diseño urbano superior)",
        "variant": "Sabor Original", "edition": "Supercans", "format_type": "lata",
        "container": "Lata sleek/alta", "volume_ml": 330, "country_lang": "Europa (EN)",
        "colors": ["rojo", "blanco", "negro"], "quantity": 1,
        "distinguishing_details": "Lata alta ilustrada estilo cómic/urbano en rojo, blanco y negro (parte superior personaje con gorro/peluca)."
    },
    {
        "id": "lata-020", "grid_pos": "C05-R2", "src": "IMG_4942.jpg", "box": [62.5, 23.5, 76.0, 47.0],
        "bed_pts": [(30.2, 52.8)], "brand": "Coca-Cola", "name": "Coca-Cola Supercans (Diseño chica 'SUPERCAN')",
        "variant": "Sabor Original", "edition": "Supercans", "format_type": "lata",
        "container": "Lata sleek/alta", "volume_ml": 330, "country_lang": "Europa (EN)",
        "colors": ["rojo", "blanco", "negro"], "quantity": 1,
        "distinguishing_details": "Lata alta con chica ilustrada en blanco/negro sobre rojo y título 'SUPERCANS' arriba."
    },
    {
        "id": "lata-021", "grid_pos": "C05-R3", "src": "IMG_4945.jpg", "box": [7.5, 7.0, 22.8, 28.0],
        "bed_pts": [(28.0, 58.0)], "brand": "Coca-Cola", "name": "Coca-Cola FIFA World Cup — NED (Países Bajos)",
        "variant": "Sabor Original", "edition": "FIFA World Cup", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["azul", "rojo", "blanco"], "quantity": 1,
        "distinguishing_details": "Franjas diagonales azules, rojas y blancas con siglas 'NED' arriba y trofeo FIFA."
    },
    {
        "id": "lata-022", "grid_pos": "C05-R4", "src": "IMG_4943.jpg", "box": [53.2, 41.5, 68.5, 62.0],
        "bed_pts": [(25.8, 66.0)], "brand": "Coca-Cola", "name": "Coca-Cola Sabor Original (Vertical roja clásica)",
        "variant": "Sabor Original", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["rojo", "blanco"], "quantity": 1,
        "distinguishing_details": "Lata roja clásica con logo Coca-Cola vertical grande y texto 'SABOR ORIGINAL'."
    },
    {
        "id": "lata-023", "grid_pos": "C05-R5", "src": "IMG_4943.jpg", "box": [70.0, 62.0, 87.5, 85.0],
        "bed_pts": [(24.0, 74.5)], "brand": "Coca-Cola", "name": "Coca-Cola × Labubu FIFA (Pose balón de fútbol)",
        "variant": "Sabor Original", "edition": "Labubu / Pop Mart", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "China (中文)",
        "colors": ["rojo", "blanco"], "quantity": 1,
        "distinguishing_details": "Edición oficial FIFA World Cup en chino (可口可乐) con Labubu dando una patada a un balón. Distinta pose que C04-R3 y C04-R5."
    },

    # ─────────────────────────── C06 ───────────────────────────
    {
        "id": "lata-024", "grid_pos": "C06-R1", "src": "IMG_4940.jpg", "box": [29.0, 14.0, 41.5, 32.5],
        "bed_pts": [(34.0, 48.0)], "brand": "Coca-Cola", "name": "Coca-Cola Sabor Original (Sleek/Alta roja)",
        "variant": "Sabor Original", "edition": "Estándar", "format_type": "lata",
        "container": "Lata sleek/alta", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["rojo", "blanco"], "quantity": 1,
        "distinguishing_details": "Formato sleek/alta (más estrecha y larga que la estándar) con logo blanco vertical sobre rojo."
    },
    {
        "id": "lata-025", "grid_pos": "C06-R2", "src": "IMG_4940.jpg", "box": [25.0, 31.5, 39.5, 55.0],
        "bed_pts": [(32.8, 53.0)], "brand": "Coca-Cola", "name": "Coca-Cola Zero Azúcar (Sleek/Alta logo negro)",
        "variant": "Zero Azúcar", "edition": "Estándar", "format_type": "lata",
        "container": "Lata sleek/alta", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["rojo", "negro"], "quantity": 1,
        "distinguishing_details": "Formato sleek/alta roja con tipografía 'Coca-Cola' grande en NEGRO y 'ZERO AZÚCAR' en vertical."
    },
    {
        "id": "lata-026", "grid_pos": "C06-R3", "src": "IMG_4945.jpg", "box": [22.0, 7.0, 38.0, 30.0],
        "bed_pts": [(30.8, 57.5)], "brand": "Coca-Cola", "name": "Coca-Cola FIFA World Cup (Roja y rosa)",
        "variant": "Sabor Original", "edition": "FIFA World Cup", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["rojo", "rosa", "blanco"], "quantity": 1,
        "distinguishing_details": "Edición FIFA en tonos rojos y rosa salmón con gráfico geométrico y trofeo blanco."
    },
    {
        "id": "lata-027", "grid_pos": "C06-R4", "src": "IMG_4945.jpg", "box": [14.0, 26.5, 30.0, 49.0],
        "bed_pts": [(28.5, 65.5)], "brand": "Coca-Cola", "name": "Coca-Cola FIFA World Cup — GER (Alemania)",
        "variant": "Sabor Original", "edition": "FIFA World Cup", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["amarillo", "negro", "rojo"], "quantity": 1,
        "distinguishing_details": "Diseño geométrico negro, rojo y amarillo con siglas 'GER' arriba y trofeo FIFA."
    },
    {
        "id": "lata-028", "grid_pos": "C06-R5", "src": "IMG_4945.jpg", "box": [27.0, 54.5, 44.5, 79.5],
        "bed_pts": [(27.0, 75.0)], "brand": "Coca-Cola", "name": "Coca-Cola × Star Wars (Chewbacca)",
        "variant": "Sabor Original", "edition": "Star Wars", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España / EU (ES)",
        "colors": ["rojo", "negro"], "quantity": 1,
        "distinguishing_details": "Retrato de Chewbacca en tono rojo/oscuro. Serie Star Wars."
    },

    # ─────────────────────────── C07 ───────────────────────────
    {
        "id": "lata-029", "grid_pos": "C07-R1", "src": "IMG_4940.jpg", "box": [39.5, 11.2, 51.0, 28.0],
        "bed_pts": [(36.5, 47.0)], "brand": "Coca-Cola", "name": "Coca-Cola Zero Azúcar (Tailandia ไม่มีน้ำตาล)",
        "variant": "Zero Azúcar", "edition": "Estándar", "format_type": "lata",
        "container": "Lata slim (250 ml)", "volume_ml": 250, "country_lang": "Tailandia (ไทย)",
        "colors": ["rojo", "negro"], "quantity": 1,
        "distinguishing_details": "Lata slim/alta roja muy estrecha con logo negro y texto tailandés 'ไม่มีน้ำตาล' (sin azúcar)."
    },
    {
        "id": "lata-030", "grid_pos": "C07-R2", "src": "IMG_4940.jpg", "box": [39.0, 26.2, 50.8, 42.0],
        "bed_pts": [(35.2, 51.5)], "brand": "Fanta", "name": "Fanta Limón — Roja ('Made with Fruit Juice')",
        "variant": "Limón", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "Internacional / EU (EN)",
        "colors": ["rojo", "amarillo", "naranja"], "quantity": 1,
        "distinguishing_details": "Lata roja con limón amarillo partido y sello verde 'Made with Fruit Juice' en inglés."
    },
    {
        "id": "lata-031", "grid_pos": "C07-R3", "src": "IMG_4940.jpg", "box": [36.5, 40.5, 49.5, 56.5],
        "bed_pts": [(33.8, 56.5)], "brand": "Fanta", "name": "Fanta Madness — Uva (Rumanía)",
        "variant": "Uva / Grape", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "Rumanía (RO)",
        "colors": ["morado", "rojo", "naranja"], "quantity": 1,
        "distinguishing_details": "Texto 'MADNESS · cu gust de struguri' en rumano sobre fondo granate/fucsia. No confundir con Fanta Grape EE. UU. (lata morada oscura)."
    },
    {
        "id": "lata-032", "grid_pos": "C07-R4", "src": "IMG_4945.jpg", "box": [36.0, 8.0, 52.0, 31.0],
        "bed_pts": [(33.0, 61.5)], "brand": "Fanta", "name": "Fanta Strawberry (EE. UU. · Logo clásico · 100% Natural)",
        "variant": "Fresa / Strawberry", "edition": "Estándar", "format_type": "lata",
        "container": "Lata 355 ml (12 fl oz)", "volume_ml": 355, "country_lang": "EE. UU. (EN · 12 fl oz)",
        "colors": ["rojo", "naranja", "verde"], "quantity": 1,
        "distinguishing_details": "Logo antiguo redondeado 'Fanta', sello verde '100% Natural Flavors' y '180 Calories'. Distinta de Fanta Strawberry EE. UU. logo nuevo (C22-R2)."
    },
    {
        "id": "lata-033", "grid_pos": "C07-R5", "src": "IMG_4945.jpg", "box": [30.0, 28.5, 46.0, 51.0],
        "bed_pts": [(31.5, 65.5)], "brand": "Coca-Cola", "name": "Coca-Cola Zero Cukru (Polonia)",
        "variant": "Zero Azúcar", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "Polonia (PL · Zero Cukru)",
        "colors": ["rojo", "negro"], "quantity": 1,
        "distinguishing_details": "Ojo: casi idéntica a la Zero española, pero lleva el texto polaco 'ZERO CUKRU' y 'ZERO KALORII' abajo."
    },
    {
        "id": "lata-034", "grid_pos": "C07-R6", "src": "IMG_4945.jpg", "box": [44.5, 46.5, 60.5, 80.5],
        "bed_pts": [(30.2, 74.5)], "brand": "Fanta", "name": "Fanta × Xbox Series X|S — Cereza Roja (500 ml)",
        "variant": "Cereza Roja", "edition": "Xbox Series X|S", "format_type": "lata",
        "container": "Lata grande (500 ml)", "volume_ml": 500, "country_lang": "España (ES)",
        "colors": ["negro", "dorado", "azul"], "quantity": 1,
        "distinguishing_details": "Lata grande de 500 ml negra/dorada de promoción Xbox Series X|S, sabor 'cereza roja' en franja roja."
    },

    # ─────────────────────────── C08 ───────────────────────────
    {
        "id": "lata-035", "grid_pos": "C08-R1", "src": "IMG_4940.jpg", "box": [50.2, 10.2, 62.0, 23.5],
        "bed_pts": [(38.5, 46.8)], "brand": "Fanta", "name": "Fanta Maracuyá",
        "variant": "Maracuyá", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "Internacional / ES",
        "colors": ["morado", "rosa", "blanco"], "quantity": 1,
        "distinguishing_details": "Fondo magenta/fucsia oscuro con banda verde/amarilla 'Maracuyá' bajo el logo FANTA."
    },
    {
        "id": "lata-036", "grid_pos": "C08-R2", "src": "IMG_4940.jpg", "box": [50.2, 22.0, 61.2, 39.5],
        "bed_pts": [(37.5, 51.0)], "brand": "Fanta", "name": "Fanta Fresa (Tailandia แฟนต้า · Segunda variante)",
        "variant": "Fresa / Strawberry", "edition": "Estándar", "format_type": "lata",
        "container": "Lata slim (250 ml)", "volume_ml": 250, "country_lang": "Tailandia (ไทย)",
        "colors": ["rojo", "blanco", "naranja"], "quantity": 1,
        "distinguishing_details": "Lata slim/alta más estrecha con logo tailandés แฟนต้า y fresa pequeña con hoja. Comparar con C02-R4 (formato 325 ml / banda azul)."
    },
    {
        "id": "lata-037", "grid_pos": "C08-R3", "src": "IMG_4940.jpg", "box": [49.0, 38.0, 60.0, 58.8],
        "bed_pts": [(36.2, 56.0)], "brand": "Fanta", "name": "Fanta Verde Frutas / Cream Soda (Tailandia แฟนต้า)",
        "variant": "Cream Soda Frutas", "edition": "Estándar", "format_type": "lata",
        "container": "Lata slim (250 ml)", "volume_ml": 250, "country_lang": "Tailandia (ไทย)",
        "colors": ["verde", "blanco", "naranja"], "quantity": 1,
        "distinguishing_details": "Lata slim verde con tipografía tailandesa แฟนต้า e iconos de frutas variadas (coco/cítrico/fruta blanca)."
    },
    {
        "id": "lata-038", "grid_pos": "C08-R4", "src": "IMG_4945.jpg", "box": [50.5, 8.0, 68.5, 31.5],
        "bed_pts": [(35.0, 61.5)], "brand": "Fanta", "name": "Fanta Strawberry & Kiwi (Logo clásico)",
        "variant": "Fresa y Kiwi", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "Europa (EN)",
        "colors": ["rojo", "verde", "azul"], "quantity": 1,
        "distinguishing_details": "Lata roja con franja verde 'Strawberry & kiwi' y rodaja de kiwi. Comparar con la segunda variante Fanta Fresa y Kiwi (C13-R3)."
    },
    {
        "id": "lata-039", "grid_pos": "C08-R5", "src": "IMG_4945.jpg", "box": [45.2, 29.5, 58.0, 48.0],
        "bed_pts": [(33.5, 65.5)], "brand": "Fanta", "name": "Fanta Orange (Mini 150 ml · EN)",
        "variant": "Naranja", "edition": "Estándar", "format_type": "lata",
        "container": "Lata mini", "volume_ml": 150, "country_lang": "Reino Unido / EU (EN)",
        "colors": ["naranja", "azul", "blanco"], "quantity": 1,
        "distinguishing_details": "Lata mini naranja con texto 'ORANGE' en inglés y tabla nutricional frontal. Distinta de Fanta Naranja/Laranja mini ES/PT (C16-R6)."
    },
    {
        "id": "lata-040", "grid_pos": "C08-R6", "src": "IMG_4945.jpg", "box": [60.2, 49.0, 77.5, 72.5],
        "bed_pts": [(33.0, 74.0)], "brand": "Coca-Cola", "name": "Coca-Cola Zero Azúcar Zero Cafeína (Negra/Dorada)",
        "variant": "Zero Azúcar Zero Cafeína", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["negro", "dorado"], "quantity": 1,
        "distinguishing_details": "Diseño clásico antiguo: lata negra con tipografía y franja dorada 'zero cafeína / zero azúcar'. Distinta de las mini rojas Zero Zero (C17-R1 y C24-R3)."
    },

    # ─────────────────────────── C09 ───────────────────────────
    {
        "id": "lata-041", "grid_pos": "C09-R1", "src": "IMG_4940.jpg", "box": [60.2, 13.0, 72.0, 26.5],
        "bed_pts": [(40.5, 47.0)], "brand": "Fanta", "name": "Fanta Piña (Naranja/Amarilla · ES)",
        "variant": "Piña", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["naranja", "amarillo", "blanco"], "quantity": 1,
        "distinguishing_details": "Lata amarilla-naranja con logo FANTA clásico y texto 'Piña' en pequeño con rodaja de piña. Distinta de Fanta Pineapple EE. UU. (355 ml)."
    },
    {
        "id": "lata-042", "grid_pos": "C09-R2", "src": "IMG_4940.jpg", "box": [60.2, 25.0, 72.2, 41.0],
        "bed_pts": [(39.5, 51.0)], "brand": "Fanta", "name": "Fanta Peach (EE. UU. · Melocotón)",
        "variant": "Melocotón / Peach", "edition": "Estándar", "format_type": "lata",
        "container": "Lata 355 ml (12 fl oz)", "volume_ml": 355, "country_lang": "EE. UU. (EN · 12 fl oz)",
        "colors": ["naranja", "rosa"], "quantity": 1,
        "distinguishing_details": "Color melocotón pastel con texto 'PEACH' en inglés y 'PEACH SODA'. Distinta de C03-R1 (China) y C09-R4 (Melocotón y Albaricoque ES)."
    },
    {
        "id": "lata-043", "grid_pos": "C09-R3", "src": "IMG_4940.jpg", "box": [59.2, 39.5, 72.0, 56.0],
        "bed_pts": [(38.5, 56.0)], "brand": "Fanta", "name": "Fanta Raspberry & Passionfruit (Roja · Logo clásico)",
        "variant": "Raspberry & Passionfruit", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "Europa (EN)",
        "colors": ["rojo", "naranja", "verde"], "quantity": 1,
        "distinguishing_details": "Lata roja/naranja con logo clásico, texto 'Raspberry & Passionfruit', fruta de la pasión amarilla y frambuesa. Distinta de la versión verde UK 59p (C16-R5)."
    },
    {
        "id": "lata-044", "grid_pos": "C09-R4", "src": "IMG_4945.jpg", "box": [64.5, 8.0, 82.0, 29.5],
        "bed_pts": [(37.5, 61.5)], "brand": "Fanta", "name": "Fanta Melocotón y Albaricoque (Sin Azúcar · Ed. Limitada)",
        "variant": "Melocotón y Albaricoque", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["rosa", "naranja", "azul"], "quantity": 1,
        "distinguishing_details": "Color salmón/melocotón con franja superior 'sin AZÚCAR' y 'EDICIÓN LIMITADA'."
    },
    {
        "id": "lata-045", "grid_pos": "C09-R5", "src": "IMG_4945.jpg", "box": [56.8, 29.5, 71.0, 48.5],
        "bed_pts": [(35.8, 66.0)], "brand": "Coca-Cola", "name": "Coca-Cola Zero Azúcar — Misterio ('?' Adivina cuál soy)",
        "variant": "Misterio (?)", "edition": "Promocional", "format_type": "lata",
        "container": "Lata mini", "volume_ml": 200, "country_lang": "España (ES)",
        "colors": ["rojo", "blanco"], "quantity": 1,
        "distinguishing_details": "Lata roja pequeña con un interrogante blanco gigante '?' y texto 'Adivina cuál soy'."
    },
    {
        "id": "lata-046", "grid_pos": "C09-R6", "src": "IMG_4945.jpg", "box": [76.2, 48.5, 93.8, 71.5],
        "bed_pts": [(36.5, 74.0)], "brand": "Coca-Cola", "name": "Coca-Cola Zero Azúcar — Creamy Vanilla",
        "variant": "Creamy Vanilla Zero", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España / EU (ES/EN)",
        "colors": ["dorado", "rojo", "blanco"], "quantity": 1,
        "distinguishing_details": "Fondo crema/dorado con remolinos, logo rojo y texto 'zero azúcar · creamy vanilla'. Distinta de las Vanilla regulares (C11-R2, C11-R5 y C16-R1)."
    },

    # ─────────────────────────── C10 ───────────────────────────
    {
        "id": "lata-047", "grid_pos": "C10-R1", "src": "IMG_4940.jpg", "box": [71.2, 13.0, 83.2, 26.5],
        "bed_pts": [(42.8, 47.0)], "brand": "Fanta", "name": "Fanta Cítricos / Naranja-Limón (Edición Polo)",
        "variant": "Naranja y Limón", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "Europa (EN)",
        "colors": ["amarillo", "naranja", "blanco"], "quantity": 1,
        "distinguishing_details": "Fondo dorado/naranja con gráfico de polo helado de rodajas de cítricos y logo negro/blanco 'Fanta'."
    },
    {
        "id": "lata-048", "grid_pos": "C10-R2", "src": "IMG_4940.jpg", "box": [71.0, 24.8, 83.2, 40.2],
        "bed_pts": [(41.8, 51.0)], "brand": "Fanta", "name": "Fanta Mezzo (Mix Naranja + Cola)",
        "variant": "Mezzo (Naranja + Cola)", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["naranja", "negro", "azul"], "quantity": 1,
        "distinguishing_details": "Lata naranja intenso con franja 'mezzo · NARANJA + COLA' bajo el logo."
    },
    {
        "id": "lata-049", "grid_pos": "C10-R3", "src": "IMG_4940.jpg", "box": [71.0, 39.2, 84.5, 55.2],
        "bed_pts": [(40.8, 55.5)], "brand": "Ocean Bomb", "name": "Ocean Bomb — Dragon Ball (Goku Super Saiyan)",
        "variant": "Agua con gas / Naranja", "edition": "Dragon Ball", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "Taiwán / Import (EN)",
        "colors": ["naranja", "amarillo", "azul"], "quantity": 1,
        "distinguishing_details": "Lata naranja oficial Ocean Bomb con ilustración de Goku niño Super Saiyan."
    },
    {
        "id": "lata-050", "grid_pos": "C10-R4", "src": "IMG_4947.jpg", "box": [16.2, 10.2, 31.2, 30.8],
        "bed_pts": [(39.8, 60.5)], "brand": "Coca-Cola", "name": "Coca-Cola Sabor Original (Mano + botella, RECÍCLAME)",
        "variant": "Sabor Original", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["rojo", "blanco"], "quantity": 1,
        "distinguishing_details": "Lata roja con mano blanca sujetando una botella de cristal y 'RECÍCLAME' vertical."
    },
    {
        "id": "lata-051", "grid_pos": "C10-R5", "src": "IMG_4945.jpg", "box": [68.8, 25.0, 84.5, 48.0],
        "bed_pts": [(38.0, 65.5)], "brand": "Fanta", "name": "Fanta Fruit Twist (Reino Unido)",
        "variant": "Fruit Twist", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "Reino Unido (EN)",
        "colors": ["rojo", "naranja", "azul"], "quantity": 1,
        "distinguishing_details": "Degradado rojo a naranja con texto 'FRUIT TWIST' e indicadores nutricionales UK en la base."
    },
    {
        "id": "lata-052", "grid_pos": "C10-R6", "src": "IMG_4947.jpg", "box": [15.0, 50.0, 30.5, 85.8],
        "bed_pts": [(39.0, 75.5)], "brand": "Coca-Cola", "name": "Coca-Cola — Botellín Aluminio Eurocopa 2016 España",
        "variant": "Sabor Original", "edition": "Eurocopa 2016", "format_type": "botellin",
        "container": "Botellín aluminio", "volume_ml": 250, "country_lang": "España (ES)",
        "colors": ["rojo", "amarillo"], "quantity": 1,
        "distinguishing_details": "Botellín de aluminio con franja amarilla-roja de la bandera de España, texto 'EURO2016 FRANCE · ESPAÑA 1964-2008-2012'."
    },

    # ─────────────────────────── C11 ───────────────────────────
    {
        "id": "lata-053", "grid_pos": "C11-R1", "src": "IMG_4937.jpg", "box": [7.2, 9.2, 20.5, 24.0],
        "bed_pts": [(45.0, 46.5)], "brand": "Coca-Cola", "name": "Coca-Cola Classic (Vertical blanca)",
        "variant": "Sabor Original", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "Internacional / EU",
        "colors": ["rojo", "blanco"], "quantity": 1,
        "distinguishing_details": "Lata roja clásica con logo vertical blanco centrado y borde superior plateado fino."
    },
    {
        "id": "lata-054", "grid_pos": "C11-R2", "src": "IMG_4937.jpg", "box": [2.2, 22.0, 17.5, 38.0],
        "bed_pts": [(44.0, 50.5)], "brand": "Coca-Cola", "name": "Coca-Cola Vanilla (EE. UU. · Diseño franja naranja · 355 ml)",
        "variant": "Vanilla", "edition": "Estándar", "format_type": "lata",
        "container": "Lata 355 ml (12 fl oz)", "volume_ml": 355, "country_lang": "EE. UU. (EN · 12 fl oz)",
        "colors": ["rojo", "naranja", "dorado"], "quantity": 1,
        "distinguishing_details": "Diseño estadounidense rojo-crema-naranja degradado con 'Vanilla' en vertical. Distinta de Classic Vanilla UK (C16-R1) y Vanilla gota crema (C11-R5)."
    },
    {
        "id": "lata-055", "grid_pos": "C11-R3", "src": "IMG_4939.jpg", "box": [54.2, 36.2, 66.8, 53.0],
        "bed_pts": [(43.0, 55.0)], "brand": "Coca-Cola", "name": "Coca-Cola Cherry (EE. UU. · Morada con cereza · 355 ml)",
        "variant": "Cherry", "edition": "Estándar", "format_type": "lata",
        "container": "Lata 355 ml (12 fl oz)", "volume_ml": 355, "country_lang": "EE. UU. (EN · 12 fl oz)",
        "colors": ["morado", "rojo", "blanco"], "quantity": 1,
        "distinguishing_details": "Morada oscura con cereza roja ilustrada y '12 FL OZ (355 mL)'. Distinta de Cherry UK burdeos (C15-R1), Cherry EE. UU. roja (C20-R3) y Coke Studio (C24-R5)."
    },
    {
        "id": "lata-056", "grid_pos": "C11-R4", "src": "IMG_4947.jpg", "box": [31.2, 9.5, 46.2, 30.8],
        "bed_pts": [(42.2, 60.0)], "brand": "Coca-Cola", "name": "Coca-Cola × Marvel — Iron Man",
        "variant": "Sabor Original", "edition": "Marvel", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["rojo", "plata"], "quantity": 1,
        "distinguishing_details": "Reactor Arc de Iron Man en plateado sobre fondo rojo 'SABOR ORIGINAL'. Colección Marvel."
    },
    {
        "id": "lata-057", "grid_pos": "C11-R5", "src": "IMG_4947.jpg", "box": [15.0, 28.0, 31.0, 52.0],
        "bed_pts": [(41.0, 65.0)], "brand": "Coca-Cola", "name": "Coca-Cola Vanilla (Banda superior crema · 355 ml)",
        "variant": "Vanilla", "edition": "Estándar", "format_type": "lata",
        "container": "Lata 355 ml (12 fl oz)", "volume_ml": 355, "country_lang": "EE. UU. (EN · 12 fl oz)",
        "colors": ["rojo", "dorado", "blanco"], "quantity": 1,
        "distinguishing_details": "Cuerpo rojo con banda superior color crema y gota de vainilla blanca en el centro. Distinta de C11-R2 (vertical)."
    },
    {
        "id": "lata-058", "grid_pos": "C11-R6", "src": "IMG_4947.jpg", "box": [29.0, 49.0, 43.2, 86.0],
        "bed_pts": [(41.5, 75.5)], "brand": "Coca-Cola", "name": "Coca-Cola — Botellín Aluminio Super Nintendo World (USJ Japón)",
        "variant": "Sabor Original", "edition": "Super Nintendo World", "format_type": "botellin",
        "container": "Botellín aluminio", "volume_ml": 250, "country_lang": "Japón (EN/JP · USJ)",
        "colors": ["rojo", "plata", "blanco"], "quantity": 1,
        "distinguishing_details": "Botellín aluminio blanco/rojo edición exclusiva Universal Studios Japan · Super Nintendo World con castillo/banderín pixelado de Mario."
    },

    # ─────────────────────────── C12 ───────────────────────────
    {
        "id": "lata-059", "grid_pos": "C12-R1", "src": "IMG_4937.jpg", "box": [18.2, 11.0, 31.2, 24.8],
        "bed_pts": [(47.0, 46.2)], "brand": "Coca-Cola", "name": "Coca-Cola Zero Sugar (Sello blanco 'NY')",
        "variant": "Zero Azúcar", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España / EU (EN)",
        "colors": ["rojo", "negro", "blanco"], "quantity": 1,
        "distinguishing_details": "Lata roja Zero con pegatina/círculo blanco en el frente donde pone 'NY' (edición viaje/New York)."
    },
    {
        "id": "lata-060", "grid_pos": "C12-R2", "src": "IMG_4937.jpg", "box": [15.0, 23.0, 29.0, 39.0],
        "bed_pts": [(46.2, 50.2)], "brand": "Coca-Cola", "name": "Coca-Cola Sabor Original (Sorteamos premios inolvidables)",
        "variant": "Sabor Original", "edition": "Promocional", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["rojo", "blanco"], "quantity": 1,
        "distinguishing_details": "Lata roja estándar con texto promocional 'Sorteamos premios inolvidables' centrado."
    },
    {
        "id": "lata-061", "grid_pos": "C12-R3", "src": "IMG_4937.jpg", "box": [13.0, 37.5, 26.2, 53.0],
        "bed_pts": [(45.2, 54.8)], "brand": "Coca-Cola", "name": "Coca-Cola × Marvel — Cómic B/N (Zero Azúcar)",
        "variant": "Zero Azúcar", "edition": "Marvel", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["rojo", "negro", "blanco"], "quantity": 1,
        "distinguishing_details": "Ilustración estilo cómic en blanco y negro sobre fondo rojo 'ZERO AZÚCAR'. Colección Marvel."
    },
    {
        "id": "lata-062", "grid_pos": "C12-R4", "src": "IMG_4947.jpg", "box": [45.5, 10.2, 60.2, 31.2],
        "bed_pts": [(44.5, 59.8)], "brand": "Coca-Cola", "name": "Coca-Cola × Marvel — Black Widow (Viuda Negra)",
        "variant": "Sabor Original", "edition": "Marvel", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["rojo", "plata"], "quantity": 1,
        "distinguishing_details": "Emblema de reloj de arena de Black Widow en plateado sobre rojo 'SABOR ORIGINAL'. Colección Marvel."
    },
    {
        "id": "lata-063", "grid_pos": "C12-R5", "src": "IMG_4947.jpg", "box": [30.2, 28.0, 46.2, 51.0],
        "bed_pts": [(43.2, 65.0)], "brand": "Fanta", "name": "Fanta Green Apple (EE. UU. · 355 ml)",
        "variant": "Manzana Verde", "edition": "Estándar", "format_type": "lata",
        "container": "Lata 355 ml (12 fl oz)", "volume_ml": 355, "country_lang": "EE. UU. (EN · 12 fl oz)",
        "colors": ["verde", "azul", "amarillo"], "quantity": 1,
        "distinguishing_details": "Verde lima con rodaja de manzana verde, 'GREEN APPLE' y '12 FL OZ (355 mL) · 140 Calories'. Distinta de C04-R4 (China)."
    },
    {
        "id": "lata-064", "grid_pos": "C12-R6", "src": "IMG_4947.jpg", "box": [43.0, 47.0, 59.5, 93.0],
        "bed_pts": [(44.2, 76.5)], "brand": "Duff", "name": "Duff Beer — Botellín Cristal (Premium Lager)",
        "variant": "Cerveza Lager", "edition": "Promocional", "format_type": "botellin",
        "container": "Botellín cristal", "volume_ml": 330, "country_lang": "Europa (EN)",
        "colors": ["rojo", "negro", "blanco"], "quantity": 1,
        "distinguishing_details": "Botellín de cristal ámbar con etiqueta roja y logo blanco/negro 'Duff BEER · PREMIUM LAGER'."
    },

    # ─────────────────────────── C13 ───────────────────────────
    {
        "id": "lata-065", "grid_pos": "C13-R1", "src": "IMG_4936.jpg", "box": [60.2, 10.5, 72.0, 28.5],
        "bed_pts": [(49.0, 46.2), (61.5, 45.2)], "brand": "Coca-Cola", "name": "Coca-Cola Creations — Dreamworld Zero Azúcar",
        "variant": "Zero Azúcar", "edition": "Creations", "format_type": "lata",
        "container": "Lata sleek/alta", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["azul", "rojo", "negro"], "quantity": 2,
        "distinguishing_details": "Lata sleek celeste/turquesa 'Dreamworld · LIMITED EDITION FLAVOUR' con formas 3D rojas. Tienes 2 unidades idénticas (C13-R1 y C19-R1)."
    },
    {
        "id": "lata-066", "grid_pos": "C13-R2", "src": "IMG_4937.jpg", "box": [28.0, 22.0, 40.2, 38.2],
        "bed_pts": [(48.2, 50.2)], "brand": "Coca-Cola", "name": "Coca-Cola Zero Sugar (Dorada / Beige)",
        "variant": "Zero Azúcar", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "Reino Unido / EU (EN)",
        "colors": ["dorado", "negro"], "quantity": 1,
        "distinguishing_details": "Color champán/dorado mate con logo negro y texto 'ZERO SUGAR · NO CALORIES' en inglés."
    },
    {
        "id": "lata-067", "grid_pos": "C13-R3", "src": "IMG_4937.jpg", "box": [25.2, 36.8, 38.0, 50.5],
        "bed_pts": [(47.5, 54.5)], "brand": "Fanta", "name": "Fanta Strawberry & Kiwi (Segunda variante roja)",
        "variant": "Fresa y Kiwi", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "Europa (EN)",
        "colors": ["rojo", "verde", "azul"], "quantity": 1,
        "distinguishing_details": "Lata estándar roja con logo FANTA clásico, banda 'Strawberry & kiwi' y rodaja verde de kiwi."
    },
    {
        "id": "lata-068", "grid_pos": "C13-R4", "src": "IMG_4947.jpg", "box": [59.8, 9.5, 74.8, 30.2],
        "bed_pts": [(46.8, 59.5)], "brand": "Coca-Cola", "name": "Coca-Cola × Marvel — Emblema casco (Sabor Original)",
        "variant": "Sabor Original", "edition": "Marvel", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["rojo", "plata"], "quantity": 1,
        "distinguishing_details": "Medallón circular plateado con emblema de casco sobre rojo 'SABOR ORIGINAL'. Colección Marvel."
    },
    {
        "id": "lata-069", "grid_pos": "C13-R5", "src": "IMG_4947.jpg", "box": [45.0, 27.5, 61.0, 50.0],
        "bed_pts": [(45.8, 64.5)], "brand": "Fanta", "name": "Fanta Sandía ('sin AZÚCARES', Verde oscuro)",
        "variant": "Sandía", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["verde", "rojo", "azul"], "quantity": 1,
        "distinguishing_details": "Fondo verde oscuro intenso con franja superior 'sin AZÚCARES añadidos' y etiqueta 'Sandía / Melancia' (ES/PT). Distinta de las Fanta Zero Sandía verde claro."
    },
    {
        "id": "lata-070", "grid_pos": "C13-R6", "src": "IMG_4947.jpg", "box": [59.5, 45.8, 76.2, 92.5],
        "bed_pts": [(47.0, 76.5)], "brand": "San Miguel", "name": "San Miguel Fresca — Botellín Cristal Transparente",
        "variant": "Cerveza Fresca", "edition": "Estándar", "format_type": "botellin",
        "container": "Botellín cristal", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["blanco", "plata", "rojo"], "quantity": 1,
        "distinguishing_details": "Botellín de cristal transparente en relieve con etiqueta 'CERVEZA SAN MIGUEL · FRESCA'."
    },

    # ─────────────────────────── C14 ───────────────────────────
    {
        "id": "lata-071", "grid_pos": "C14-R1", "src": "IMG_4936.jpg", "box": [1.5, 12.2, 15.2, 27.0],
        "bed_pts": [(51.0, 46.8)], "brand": "Coca-Cola", "name": "Coca-Cola Zero Limón (Roja · Banda superior amarilla)",
        "variant": "Limón Zero Azúcar", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["rojo", "amarillo"], "quantity": 1,
        "distinguishing_details": "Cuerpo rojo con banda superior amarilla 'LIMÓN' y rodaja de limón. Distinta de la amarilla entera (C14-R2) y la de banda degradada negro/amarillo (C24-R1)."
    },
    {
        "id": "lata-072", "grid_pos": "C14-R2", "src": "IMG_4937.jpg", "box": [39.0, 26.2, 50.8, 42.2],
        "bed_pts": [(50.2, 50.8)], "brand": "Coca-Cola", "name": "Coca-Cola Zero Azúcar Limón (Amarilla entera)",
        "variant": "Limón Zero Azúcar", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["amarillo", "negro"], "quantity": 1,
        "distinguishing_details": "Lata completamente amarilla con logo negro 'Coca-Cola ZERO AZÚCAR · SABORES'."
    },
    {
        "id": "lata-073", "grid_pos": "C14-R3", "src": "IMG_4937.jpg", "box": [37.5, 40.2, 49.5, 57.5],
        "bed_pts": [(49.8, 55.2), (69.5, 73.5)], "brand": "Fanta", "name": "Fanta Zero Azúcar Sandía (Verde claro)",
        "variant": "Sandía Zero Azúcar", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["verde", "azul", "rojo"], "quantity": 2,
        "distinguishing_details": "Verde claro/menta con logo azul FANTA 'zero azúcar' y dibujo de sandía roja. Tienes 2 unidades idénticas (C14-R3 y C21-R4)."
    },
    {
        "id": "lata-074", "grid_pos": "C14-R4", "src": "IMG_4948.jpg", "box": [37.0, 16.0, 50.5, 32.0],
        "bed_pts": [(49.0, 60.0)], "brand": "Coca-Cola", "name": "Coca-Cola × Marvel — Capitán América (Zero Azúcar)",
        "variant": "Zero Azúcar", "edition": "Marvel", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["rojo", "negro", "plata"], "quantity": 1,
        "distinguishing_details": "Escudo estrella de Capitán América en plateado sobre rojo 'ZERO AZÚCAR'. Colección Marvel."
    },
    {
        "id": "lata-075", "grid_pos": "C14-R5", "src": "IMG_4947.jpg", "box": [60.2, 27.2, 75.0, 49.0],
        "bed_pts": [(48.5, 64.8)], "brand": "Fanta", "name": "Fanta Limón / Limão (Amarilla/Azul · ES/PT)",
        "variant": "Limón", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España / Portugal (ES/PT)",
        "colors": ["amarillo", "azul", "blanco"], "quantity": 1,
        "distinguishing_details": "Amarilla con diseño clásico, texto 'Limón / Limão' bilingüe y salpicaduras azules. Distinta de Fanta Zero azúcares añadidos Limón (C19-R3)."
    },
    {
        "id": "lata-076", "grid_pos": "C14-R6", "src": "IMG_4948.jpg", "box": [31.5, 49.5, 48.0, 77.5],
        "bed_pts": [(50.2, 75.0)], "brand": "Fanta", "name": "Fanta Sandía (China 芬达 西瓜味)",
        "variant": "Sandía", "edition": "Estándar", "format_type": "lata",
        "container": "Lata sleek/alta", "volume_ml": 330, "country_lang": "China (中文)",
        "colors": ["rojo", "azul", "verde"], "quantity": 1,
        "distinguishing_details": "Lata alta/sleek ROJA con logo chino 芬达 e ilustración de sandía verde/roja (西瓜味汽水)."
    },

    # ─────────────────────────── C15 ───────────────────────────
    {
        "id": "lata-077", "grid_pos": "C15-R1", "src": "IMG_4936.jpg", "box": [14.5, 14.0, 27.5, 28.0],
        "bed_pts": [(53.2, 46.5)], "brand": "Coca-Cola", "name": "Coca-Cola Cherry (Morada burdeos · UK/EU)",
        "variant": "Cherry", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "Reino Unido / EU (EN)",
        "colors": ["morado", "blanco"], "quantity": 1,
        "distinguishing_details": "Lata morada burdeos lisa con 'Cherry' arriba y 'FLAVOURS' en lateral. Distinta de Cherry EE. UU. morada con cereza (C11-R3), Cherry EE. UU. roja (C20-R3) y Coke Studio (C24-R5)."
    },
    {
        "id": "lata-078", "grid_pos": "C15-R2", "src": "IMG_4936.jpg", "box": [12.0, 25.8, 25.5, 41.5],
        "bed_pts": [(52.5, 50.5)], "brand": "Coca-Cola", "name": "Coca-Cola Comparte — Nombre 'Gonzalo'",
        "variant": "Sabor Original", "edition": "Nombres (Gonzalo)", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["rojo", "blanco"], "quantity": 1,
        "distinguishing_details": "Edición personalizada 'Comparte una Coca-Cola con Gonzalo'."
    },
    {
        "id": "lata-079", "grid_pos": "C15-R3", "src": "IMG_4937.jpg", "box": [48.2, 40.5, 60.5, 57.5],
        "bed_pts": [(52.0, 55.2)], "brand": "Fanta", "name": "Fanta Zero Azúcar Frambuesa (Rosa)",
        "variant": "Frambuesa Zero Azúcar", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["rosa", "azul"], "quantity": 1,
        "distinguishing_details": "Rosa intenso con logo azul 'FANTA zero azúcar' y dibujo de frambuesa."
    },
    {
        "id": "lata-080", "grid_pos": "C15-R4", "src": "IMG_4949.jpg", "box": [7.2, 18.0, 22.8, 34.0],
        "bed_pts": [(51.5, 60.0)], "brand": "Coca-Cola", "name": "Coca-Cola × Marvel — Emblema perfil (Zero Azúcar)",
        "variant": "Zero Azúcar", "edition": "Marvel", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["rojo", "negro", "plata"], "quantity": 1,
        "distinguishing_details": "Ilustración circular plateada con perfil de héroe sobre rojo 'ZERO AZÚCAR'. Colección Marvel."
    },
    {
        "id": "lata-081", "grid_pos": "C15-R5", "src": "IMG_4948.jpg", "box": [34.5, 29.0, 49.5, 51.0],
        "bed_pts": [(51.0, 64.8)], "brand": "Fanta", "name": "Fanta Exotic (Verde lima · Logo clásico)",
        "variant": "Exotic", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "Europa (EN)",
        "colors": ["verde", "naranja", "azul"], "quantity": 1,
        "distinguishing_details": "Verde lima brillante con etiqueta 'Exotic' y frutas tropicales. Distinta de Fanta Exotic logo nuevo con etiqueta nutricional UK 175kcal (C25-R5)."
    },
    {
        "id": "lata-082", "grid_pos": "C15-R6", "src": "IMG_4948.jpg", "box": [46.5, 50.0, 61.5, 79.0],
        "bed_pts": [(53.0, 75.0)], "brand": "Fanta", "name": "Fanta Soda Kem Trái Cây (Vietnam · Verde)",
        "variant": "Cream Soda Frutas", "edition": "Estándar", "format_type": "lata",
        "container": "Lata sleek/alta", "volume_ml": 320, "country_lang": "Vietnam (VI)",
        "colors": ["verde", "azul", "amarillo"], "quantity": 1,
        "distinguishing_details": "Lata alta/sleek verde con subtítulo vietnamita 'hương soda kem trái cây' y dibujo de frutas tropicales amarillas."
    },

    # ─────────────────────────── C16 ───────────────────────────
    {
        "id": "lata-083", "grid_pos": "C16-R1", "src": "IMG_4936.jpg", "box": [26.0, 11.8, 39.0, 26.8],
        "bed_pts": [(55.5, 46.2)], "brand": "Coca-Cola", "name": "Coca-Cola Classic Vanilla (Espiral crema · UK)",
        "variant": "Vanilla", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "Reino Unido / EU (EN)",
        "colors": ["rojo", "dorado", "blanco"], "quantity": 1,
        "distinguishing_details": "Texto 'CLASSIC · VANILLA' en la parte superior y espiral crema/dorada debajo del logo. Distinta de C11-R2 y C11-R5."
    },
    {
        "id": "lata-084", "grid_pos": "C16-R2", "src": "IMG_4936.jpg", "box": [24.0, 24.5, 37.5, 41.0],
        "bed_pts": [(54.8, 50.2)], "brand": "Coca-Cola", "name": "Diet Coke Cherry (Plata · Reino Unido)",
        "variant": "Cherry Light", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "Reino Unido (EN)",
        "colors": ["plata", "rojo"], "quantity": 1,
        "distinguishing_details": "Lata plateada 'Diet Coke · no calories cherry' con cereza roja ilustrada."
    },
    {
        "id": "lata-085", "grid_pos": "C16-R3", "src": "IMG_4936.jpg", "box": [22.5, 39.5, 35.5, 57.0],
        "bed_pts": [(54.2, 55.0)], "brand": "Fanta", "name": "Fanta × Beetlejuice — Beetlejuice (Naranja y Negro)",
        "variant": "Edición Beetlejuice", "edition": "Beetlejuice", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["naranja", "negro", "blanco"], "quantity": 1,
        "distinguishing_details": "Fondo rayado naranja/negro con Beetlejuice y texto 'ATRÉVETE A ESCANEAR' + QR. Colección Beetlejuice (4 en total)."
    },
    {
        "id": "lata-086", "grid_pos": "C16-R4", "src": "IMG_4948.jpg", "box": [63.5, 16.5, 78.0, 32.0],
        "bed_pts": [(53.8, 59.8)], "brand": "Coca-Cola", "name": "Coca-Cola × Marvel — Loki (Zero Azúcar)",
        "variant": "Zero Azúcar", "edition": "Marvel", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["rojo", "negro", "plata"], "quantity": 1,
        "distinguishing_details": "Casco con cuernos de Loki en plateado sobre fondo rojo 'ZERO AZÚCAR'. Colección Marvel."
    },
    {
        "id": "lata-087", "grid_pos": "C16-R5", "src": "IMG_4948.jpg", "box": [49.0, 30.0, 64.5, 52.8],
        "bed_pts": [(53.5, 64.8)], "brand": "Fanta", "name": "Fanta Raspberry & Passionfruit (59p · Reino Unido)",
        "variant": "Raspberry & Passionfruit", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "Reino Unido (EN · 59p)",
        "colors": ["verde", "naranja", "azul"], "quantity": 1,
        "distinguishing_details": "Verde con borde superior azul marino '59p' impreso y frutas (naranja, frambuesa, fruta de la pasión)."
    },
    {
        "id": "lata-088", "grid_pos": "C16-R6", "src": "IMG_4948.jpg", "box": [61.5, 50.0, 78.5, 73.8],
        "bed_pts": [(56.0, 73.5)], "brand": "Fanta", "name": "Fanta Naranja / Laranja (Mini · ES/PT)",
        "variant": "Naranja", "edition": "Estándar", "format_type": "lata",
        "container": "Lata mini", "volume_ml": 250, "country_lang": "España / Portugal (ES/PT)",
        "colors": ["naranja", "azul"], "quantity": 1,
        "distinguishing_details": "Lata pequeña naranja con borde dentado azul y texto 'Naranja / Laranja'. Distinta de C08-R5 (mini UK 150 ml)."
    },

    # ─────────────────────────── C17 ───────────────────────────
    {
        "id": "lata-089", "grid_pos": "C17-R1", "src": "IMG_4936.jpg", "box": [38.0, 14.0, 49.0, 29.0],
        "bed_pts": [(57.8, 46.5), (71.5, 50.5)], "brand": "Coca-Cola", "name": "Coca-Cola Zero Azúcar Zero Cafeína (Mini / Sleek roja)",
        "variant": "Zero Azúcar Zero Cafeína", "edition": "Estándar", "format_type": "lata",
        "container": "Lata slim (250 ml)", "volume_ml": 200, "country_lang": "España (ES)",
        "colors": ["rojo", "dorado", "negro"], "quantity": 2,
        "distinguishing_details": "Lata estrecha roja con banda dorada 'ZERO AZÚCAR · ZERO CAFEÍNA'. Tienes 2 unidades idénticas (C17-R1 y C24-R3)."
    },
    {
        "id": "lata-090", "grid_pos": "C17-R2", "src": "IMG_4936.jpg", "box": [36.5, 26.5, 48.0, 42.0],
        "bed_pts": [(57.2, 50.8)], "brand": "Coca-Cola", "name": "Coca-Cola Light Sin Cafeína (Dorada)",
        "variant": "Light Sin Cafeína", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["dorado", "rojo"], "quantity": 1,
        "distinguishing_details": "Lata dorada metálica brillante con letras rojas 'light · SIN CAFEÍNA'."
    },
    {
        "id": "lata-091", "grid_pos": "C17-R3", "src": "IMG_4936.jpg", "box": [35.5, 40.0, 48.0, 57.0],
        "bed_pts": [(56.5, 55.2)], "brand": "Coca-Cola", "name": "Coca-Cola Zero Azúcar (Sorteamos premios inolvidables)",
        "variant": "Zero Azúcar", "edition": "Promocional", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["rojo", "negro"], "quantity": 1,
        "distinguishing_details": "Lata roja Zero con texto promocional 'Sorteamos premios inolvidables'. Pareja de la Original C12-R2."
    },
    {
        "id": "lata-092", "grid_pos": "C17-R4", "src": "IMG_4935.jpg", "box": [8.5, 50.2, 24.5, 69.5],
        "bed_pts": [(56.2, 59.8), (71.0, 58.0)], "brand": "Coca-Cola", "name": "Coca-Cola Sabor Original (Tu pase a un verano único · Festival)",
        "variant": "Sabor Original", "edition": "Verano / Festivales", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["rojo", "verde", "blanco"], "quantity": 2,
        "distinguishing_details": "Banda verde/turquesa 'TU PASE A UN VERANO ÚNICO' (584 kJ / 139 kcal). Tienes 2 unidades idénticas (C17-R4 y C22-R3)."
    },
    {
        "id": "lata-093", "grid_pos": "C17-R5", "src": "IMG_4949.jpg", "box": [19.5, 31.5, 36.0, 52.8],
        "bed_pts": [(56.2, 65.0)], "brand": "Fanta", "name": "Fanta Pineapple (EE. UU. · 355 ml)",
        "variant": "Piña", "edition": "Estándar", "format_type": "lata",
        "container": "Lata 355 ml (12 fl oz)", "volume_ml": 355, "country_lang": "EE. UU. (EN · 12 fl oz)",
        "colors": ["amarillo", "azul", "naranja"], "quantity": 1,
        "distinguishing_details": "Amarilla brillante con 'CAFFEINE FREE', 'PINEAPPLE FLAVORED SODA' y '12 FL OZ (355 mL)'. Distinta de C09-R1 (Fanta Piña ES)."
    },

    # ─────────────────────────── C18 ───────────────────────────
    {
        "id": "lata-094", "grid_pos": "C18-R1", "src": "IMG_4936.jpg", "box": [49.2, 10.5, 61.8, 26.2],
        "bed_pts": [(59.5, 45.8)], "brand": "Coca-Cola", "name": "Coca-Cola Life (Verde · Lower calorie)",
        "variant": "Life", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "Reino Unido / EU (EN)",
        "colors": ["verde", "blanco"], "quantity": 1,
        "distinguishing_details": "Lata verde oscuro 'Coca-Cola life · lower calorie, sweetness from natural sources' (con stevia)."
    },
    {
        "id": "lata-095", "grid_pos": "C18-R2", "src": "IMG_4936.jpg", "box": [48.5, 23.0, 61.0, 40.0],
        "bed_pts": [(59.2, 50.0), (77.5, 52.0)], "brand": "Jack Daniel's & Coca-Cola", "name": "Jack Daniel's & Coca-Cola (Alc. 5% Vol. · 330 ml)",
        "variant": "Cóctel con whisky", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España / EU (EN)",
        "colors": ["negro", "blanco", "rojo"], "quantity": 2,
        "distinguishing_details": "Lata negra 'Jack Daniel's Old No.7 Tennessee Whiskey mixed with Coca-Cola · 330ml e · Alc. 5% Vol.'. Tienes 2 unidades idénticas (C18-R2 y C25-R3)."
    },
    {
        "id": "lata-096", "grid_pos": "C18-R3", "src": "IMG_4936.jpg", "box": [47.2, 38.0, 59.8, 54.0],
        "bed_pts": [(58.8, 54.8)], "brand": "Fanta", "name": "Fanta × Beetlejuice — Limón (Delia / Mujer)",
        "variant": "Limón Beetlejuice", "edition": "Beetlejuice", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["amarillo", "negro"], "quantity": 1,
        "distinguishing_details": "Fondo amarillo 'FANTA BEETLEJUICE BEETLEJUICE' con retrato de Delia/mujer. Colección Beetlejuice."
    },
    {
        "id": "lata-097", "grid_pos": "C18-R4", "src": "IMG_4936.jpg", "box": [49.0, 52.0, 61.2, 76.0],
        "bed_pts": [(58.8, 59.5)], "brand": "Coca-Cola", "name": "Coca-Cola Creations — Y3000 Zero Azúcar (IA)",
        "variant": "Zero Azúcar", "edition": "Creations", "format_type": "lata",
        "container": "Lata sleek/alta", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["morado", "azul", "rosa"], "quantity": 1,
        "distinguishing_details": "Lata sleek pixelada azul/morada/rosa '3000 · Sabor Inspirado en el Futuro · Co-Creado con IA'."
    },
    {
        "id": "lata-098", "grid_pos": "C18-R5", "src": "IMG_4949.jpg", "box": [35.0, 32.0, 50.8, 53.5],
        "bed_pts": [(58.5, 64.5)], "brand": "Coca-Cola", "name": "Coca-Cola Sabor Original (Clásica 330 ml)",
        "variant": "Sabor Original", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["rojo", "blanco"], "quantity": 1,
        "distinguishing_details": "Lata clásica horizontal roja con tabla nutricional ovalada 'Esta lata de 330 ml contiene'."
    },

    # ─────────────────────────── C19 ───────────────────────────
    {
        "id": "lata-099", "grid_pos": "C19-R2", "src": "IMG_4936.jpg", "box": [59.2, 26.8, 70.8, 42.0],
        "bed_pts": [(61.5, 50.0)], "brand": "Fanta", "name": "Fanta Zero Azúcares Añadidos Naranja (4% zumo)",
        "variant": "Naranja Zero Azúcar", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["naranja", "azul"], "quantity": 1,
        "distinguishing_details": "Naranja moderno con 'zero azúcares añadidos · 4% de zumo' y logo azul FANTA."
    },
    {
        "id": "lata-100", "grid_pos": "C19-R3", "src": "IMG_4936.jpg", "box": [59.0, 40.0, 72.0, 57.0],
        "bed_pts": [(61.2, 54.5)], "brand": "Fanta", "name": "Fanta Zero Azúcares Añadidos Limón (1% zumo)",
        "variant": "Limón Zero Azúcar", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["amarillo", "azul"], "quantity": 1,
        "distinguishing_details": "Amarilla moderna 'zero azúcares añadidos · 1% de zumo'. Distinta de lata-075 (Limón/Limão clásico)."
    },
    {
        "id": "lata-101", "grid_pos": "C19-R4", "src": "IMG_4936.jpg", "box": [59.5, 56.0, 74.0, 74.5],
        "bed_pts": [(61.2, 59.5)], "brand": "Coca-Cola", "name": "Coca-Cola Light (Plateada · RECÍCLAME)",
        "variant": "Light", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["plata", "rojo"], "quantity": 1,
        "distinguishing_details": "Lata plateada clásica 'Coca-Cola light' con 'RECÍCLAME' vertical."
    },
    {
        "id": "lata-102", "grid_pos": "C19-R5", "src": "IMG_4949.jpg", "box": [49.0, 33.2, 65.5, 55.0],
        "bed_pts": [(61.5, 64.5), (64.2, 64.2)], "brand": "Dr Pepper", "name": "Dr Pepper (MULTIPACK CAN · 330 ml)",
        "variant": "Sabor Original", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "Reino Unido / EU (EN)",
        "colors": ["morado", "rojo", "blanco"], "quantity": 2,
        "distinguishing_details": "Color burdeos/cereza oscuro con banda superior 'MULTIPACK CAN'. Tienes 2 unidades idénticas (C19-R5 y C20-R4)."
    },
    {
        "id": "lata-103", "grid_pos": "C19-R6", "src": "IMG_4949.jpg", "box": [45.5, 55.0, 63.0, 78.5],
        "bed_pts": [(61.5, 73.5)], "brand": "Coca-Cola", "name": "Coca-Cola Cherry Zero Azúcar (Borde superior morado)",
        "variant": "Cherry Zero Azúcar", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["rojo", "morado", "negro"], "quantity": 1,
        "distinguishing_details": "Cuerpo rojo 'ZERO AZÚCAR' con banda superior morada/fucsia donde dice 'Cherry'."
    },

    # ─────────────────────────── C20 ───────────────────────────
    {
        "id": "lata-104", "grid_pos": "C20-R1", "src": "IMG_4936.jpg", "box": [69.0, 24.0, 81.2, 41.0],
        "bed_pts": [(64.5, 49.0)], "brand": "Coca-Cola", "name": "Coca-Cola × Oreo Limited Edition Zero Azúcar",
        "variant": "Zero Azúcar Oreo", "edition": "Creations", "format_type": "lata",
        "container": "Lata sleek/alta", "volume_ml": 250, "country_lang": "España (ES)",
        "colors": ["negro", "blanco"], "quantity": 1,
        "distinguishing_details": "Lata slim/alta negra y blanca con galletas Oreo apiladas en el centro. Edición limitada."
    },
    {
        "id": "lata-105", "grid_pos": "C20-R2", "src": "IMG_4936.jpg", "box": [69.5, 39.2, 83.8, 57.0],
        "bed_pts": [(64.0, 54.0)], "brand": "Fanta", "name": "Fanta Berry (EE. UU. · Azul · Logo nuevo · 355 ml)",
        "variant": "Berry", "edition": "Estándar", "format_type": "lata",
        "container": "Lata 355 ml (12 fl oz)", "volume_ml": 355, "country_lang": "EE. UU. (EN · 12 fl oz)",
        "colors": ["azul", "rosa", "blanco"], "quantity": 1,
        "distinguishing_details": "Azul celeste con el logo NUEVO moderno de FANTA y bayas. Distinta de Fanta Berry EE. UU. logo antiguo (C23-R2)."
    },
    {
        "id": "lata-106", "grid_pos": "C20-R3", "src": "IMG_4936.jpg", "box": [71.0, 55.2, 87.5, 74.5],
        "bed_pts": [(64.0, 59.0)], "brand": "Coca-Cola", "name": "Coca-Cola Cherry (EE. UU. · Roja · 355 ml)",
        "variant": "Cherry", "edition": "Estándar", "format_type": "lata",
        "container": "Lata 355 ml (12 fl oz)", "volume_ml": 355, "country_lang": "EE. UU. (EN · 12 fl oz)",
        "colors": ["rojo", "blanco"], "quantity": 1,
        "distinguishing_details": "Roja con banda superior color burdeos 'Cherry' y texto inglés 'Cherry Flavored Coke & Other Natural Flavors'."
    },
    {
        "id": "lata-107", "grid_pos": "C20-R5", "src": "IMG_4949.jpg", "box": [61.5, 54.5, 78.5, 79.0],
        "bed_pts": [(64.5, 73.5)], "brand": "Coca-Cola", "name": "Coca-Cola Spiced (EE. UU. · 355 ml)",
        "variant": "Spiced", "edition": "Estándar", "format_type": "lata",
        "container": "Lata 355 ml (12 fl oz)", "volume_ml": 355, "country_lang": "EE. UU. (EN · 355 mL)",
        "colors": ["morado", "rojo", "rosa"], "quantity": 1,
        "distinguishing_details": "Degradado frambuesa/morado con ondas y texto 'SPICED' grande debajo del logo · '355 mL'."
    },

    # ─────────────────────────── C21 ───────────────────────────
    {
        "id": "lata-108", "grid_pos": "C21-R1", "src": "IMG_4936.jpg", "box": [80.0, 39.2, 93.0, 57.0],
        "bed_pts": [(67.0, 53.5)], "brand": "Coca-Cola", "name": "Coca-Cola Plus Coffee Sin Azúcar (250 ml)",
        "variant": "Plus Coffee", "edition": "Estándar", "format_type": "lata",
        "container": "Lata slim (250 ml)", "volume_ml": 250, "country_lang": "España (ES)",
        "colors": ["rojo", "negro"], "quantity": 1,
        "distinguishing_details": "Lata slim roja-granate con trama de puntos negros, texto 'PLUS COFFEE · SIN AZÚCAR' y 'GRANOS DE CAFÉ'."
    },
    {
        "id": "lata-109", "grid_pos": "C21-R2", "src": "IMG_4936.jpg", "box": [82.0, 56.0, 100.0, 76.0],
        "bed_pts": [(67.0, 58.5)], "brand": "Fanta", "name": "Fanta × Beetlejuice — Haunted Apple (EN/FR · 355 ml)",
        "variant": "Haunted Apple", "edition": "Beetlejuice", "format_type": "lata",
        "container": "Lata 355 ml (12 fl oz)", "volume_ml": 355, "country_lang": "Canadá / Francia (EN/FR)",
        "colors": ["negro", "verde", "blanco"], "quantity": 1,
        "distinguishing_details": "Bilingüe EN/FR 'haunted apple / pomme hantée', rayas blancas/negras con Beetlejuice y manzana verde. Colección Beetlejuice."
    },
    {
        "id": "lata-110", "grid_pos": "C21-R3", "src": "IMG_4949.jpg", "box": [78.0, 34.0, 91.5, 58.0],
        "bed_pts": [(66.8, 64.0), (69.0, 63.8)], "brand": "Coca-Cola", "name": "Coca-Cola Energy Sin Azúcar (250 ml)",
        "variant": "Energy Sin Azúcar", "edition": "Estándar", "format_type": "lata",
        "container": "Lata slim (250 ml)", "volume_ml": 250, "country_lang": "España / EU (ES/EN)",
        "colors": ["rojo", "negro", "blanco"], "quantity": 2,
        "distinguishing_details": "Lata slim negra y roja con ondas y 'ENERGY' vertical · 'SIN AZÚCAR' arriba. Tienes 2 unidades idénticas (C21-R3 y C22-R4)."
    },

    # ─────────────────────────── C22 ───────────────────────────
    {
        "id": "lata-111", "grid_pos": "C22-R1", "src": "IMG_4935.jpg", "box": [5.5, 17.5, 20.5, 34.5],
        "bed_pts": [(70.5, 48.0)], "brand": "Coca-Cola", "name": "Coca-Cola Zero Azúcar Lima (Roja · Banda superior verde)",
        "variant": "Lima Zero Azúcar", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["rojo", "verde"], "quantity": 1,
        "distinguishing_details": "Cuerpo rojo 'ZERO AZÚCAR' con banda superior verde lima donde dice 'Lima'."
    },
    {
        "id": "lata-112", "grid_pos": "C22-R2", "src": "IMG_4935.jpg", "box": [5.5, 32.5, 21.0, 50.5],
        "bed_pts": [(71.0, 53.0)], "brand": "Fanta", "name": "Fanta Strawberry (EE. UU. · Logo nuevo · 355 ml)",
        "variant": "Fresa / Strawberry", "edition": "Estándar", "format_type": "lata",
        "container": "Lata 355 ml (12 fl oz)", "volume_ml": 355, "country_lang": "EE. UU. (EN · 12 fl oz)",
        "colors": ["rojo", "azul", "blanco"], "quantity": 1,
        "distinguishing_details": "Logo NUEVO moderno azul de FANTA sobre rojo con fresa y '12 FL OZ (355 mL)'. Distinta de Fanta Strawberry EE. UU. logo clásico (C07-R4)."
    },
    {
        "id": "lata-114", "grid_pos": "C22-R4", "src": "IMG_4935.jpg", "box": [3.5, 68.2, 22.0, 90.5],
        "bed_pts": [(71.2, 63.5)], "brand": "Mahou", "name": "Mahou × Founders Brewing — Session IPA (Arte)",
        "variant": "Cerveza Session IPA", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["blanco", "azul", "rojo"], "quantity": 1,
        "distinguishing_details": "Lata ilustrada estilo pop art multicolor 'Mahou · IPA · Founders Brewing'."
    },
    {
        "id": "lata-115", "grid_pos": "C22-R5", "src": "IMG_4951.jpg", "box": [5.5, 55.2, 24.5, 84.5],
        "bed_pts": [(71.8, 74.5)], "brand": "Coca-Cola", "name": "Coca-Cola Creations — K-Wave Zero Azúcar (ES/한글)",
        "variant": "Zero Azúcar K-Wave", "edition": "Creations", "format_type": "lata",
        "container": "Lata sleek/alta", "volume_ml": 330, "country_lang": "España / Corea (ES/한글)",
        "colors": ["plata", "azul", "morado"], "quantity": 1,
        "distinguishing_details": "Lata sleek degradado plata-turquesa-lila con caracteres coreanos '콜라' y 'RECÍCLAME / RECICLA-ME'."
    },

    # ─────────────────────────── C23 ───────────────────────────
    {
        "id": "lata-116", "grid_pos": "C23-R1", "src": "IMG_4935.jpg", "box": [27.0, 14.0, 40.5, 31.8],
        "bed_pts": [(73.5, 47.0)], "brand": "Fanta", "name": "Fanta × Beetlejuice — Strawberry (Lydia Deetz)",
        "variant": "Fresa Beetlejuice", "edition": "Beetlejuice", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "EE. UU. / EU (EN)",
        "colors": ["rojo", "negro", "azul"], "quantity": 1,
        "distinguishing_details": "Retrato de Lydia Deetz sobre fondo rojo con pepitas negras y logo 'FANTA Strawberry · BEETLEJUICE'."
    },
    {
        "id": "lata-117", "grid_pos": "C23-R2", "src": "IMG_4935.jpg", "box": [27.0, 29.5, 43.0, 48.8],
        "bed_pts": [(74.0, 52.0)], "brand": "Fanta", "name": "Fanta Berry (EE. UU. · Azul · Logo clásico · 355 ml)",
        "variant": "Berry", "edition": "Estándar", "format_type": "lata",
        "container": "Lata 355 ml (12 fl oz)", "volume_ml": 355, "country_lang": "EE. UU. (EN · 12 fl oz)",
        "colors": ["azul", "blanco", "verde"], "quantity": 1,
        "distinguishing_details": "Logo antiguo redondeado 'Fanta', sello '100% Natural Flavors' y '160 Calories'. Distinta de lata-105 (logo moderno nuevo)."
    },
    {
        "id": "lata-118", "grid_pos": "C23-R3", "src": "IMG_4935.jpg", "box": [29.0, 47.0, 45.0, 67.2],
        "bed_pts": [(74.5, 57.5)], "brand": "Fanta", "name": "Fanta Grape (EE. UU. · Morada · Caffeine Free)",
        "variant": "Uva / Grape", "edition": "Estándar", "format_type": "lata",
        "container": "Lata 355 ml (12 fl oz)", "volume_ml": 355, "country_lang": "EE. UU. (EN · 12 fl oz)",
        "colors": ["morado", "blanco"], "quantity": 1,
        "distinguishing_details": "Morada oscura con racimo de uvas, 'CAFFEINE FREE' arriba y 'GRAPE FLAVORED SODA'."
    },
    {
        "id": "lata-119", "grid_pos": "C23-R4", "src": "IMG_4935.jpg", "box": [27.0, 66.2, 44.0, 88.2],
        "bed_pts": [(75.5, 62.5)], "brand": "Fanta", "name": "Fanta Mango & Passionfruit (59p · Reino Unido)",
        "variant": "Mango & Passionfruit", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "Reino Unido (EN · 59p)",
        "colors": ["morado", "naranja", "azul"], "quantity": 1,
        "distinguishing_details": "Lata morada brillante con círculo naranja, sello de precio '59p' impreso arriba y 'MANGO & PASSIONFRUIT FLAVOUR'."
    },
    {
        "id": "lata-120", "grid_pos": "C23-R5", "src": "IMG_4951.jpg", "box": [24.2, 61.5, 43.0, 86.2],
        "bed_pts": [(75.0, 75.0)], "brand": "Fanta", "name": "Fanta Zero Azúcar Tutti Frutti (Edición Limitada)",
        "variant": "Tutti Frutti Zero Azúcar", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["morado", "amarillo", "rosa"], "quantity": 1,
        "distinguishing_details": "Multicolor (franjas morado, amarillo, verde y rosa) con banda superior 'LIMITED EDITION' y texto 'TUTTI FRUTTI'."
    },

    # ─────────────────────────── C24 ───────────────────────────
    {
        "id": "lata-121", "grid_pos": "C24-R1", "src": "IMG_4935.jpg", "box": [41.2, 10.5, 54.0, 26.8],
        "bed_pts": [(76.5, 45.5)], "brand": "Coca-Cola", "name": "Coca-Cola Zero Azúcar Limón (Banda amarilla degradada)",
        "variant": "Limón Zero Azúcar", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["rojo", "amarillo", "negro"], "quantity": 1,
        "distinguishing_details": "Logo negro 'Coca-Cola ZERO AZÚCAR' sobre rojo con banda superior degradada amarilla 'Limón' (sin rodaja). Distinta de C14-R1 y C14-R2."
    },
    {
        "id": "lata-122", "grid_pos": "C24-R2", "src": "IMG_4935.jpg", "box": [41.2, 24.5, 54.5, 46.8],
        "bed_pts": [(77.0, 50.5)], "brand": "Coca-Cola", "name": "Coca-Cola Creations — Movement Zero Azúcar (Rosalía)",
        "variant": "Zero Azúcar Movement", "edition": "Creations", "format_type": "lata",
        "container": "Lata sleek/alta", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["negro", "rosa", "blanco"], "quantity": 1,
        "distinguishing_details": "Lata sleek negra/rosa degradada con tipografía manuscrita y firma 'ROSALÍA' en rosa."
    },
    {
        "id": "lata-123", "grid_pos": "C24-R4", "src": "IMG_4935.jpg", "box": [43.0, 61.5, 58.2, 82.8],
        "bed_pts": [(77.8, 61.5)], "brand": "Coca-Cola", "name": "Coca-Cola Sabor Original — Navidad (Papá Noel)",
        "variant": "Sabor Original", "edition": "Navidad", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["rojo", "blanco"], "quantity": 1,
        "distinguishing_details": "Ilustración clásica de Papá Noel bebiendo Coca-Cola sobre fondo rojo 'SABOR ORIGINAL'."
    },
    {
        "id": "lata-124", "grid_pos": "C24-R5", "src": "IMG_4951.jpg", "box": [40.2, 56.5, 58.8, 86.2],
        "bed_pts": [(78.2, 74.5)], "brand": "Coca-Cola", "name": "Coca-Cola Cherry — Coke Studio (Sleek morada · Batería)",
        "variant": "Cherry", "edition": "Coke Studio", "format_type": "lata",
        "container": "Lata sleek/alta", "volume_ml": 330, "country_lang": "Reino Unido / EU (EN)",
        "colors": ["morado", "blanco"], "quantity": 1,
        "distinguishing_details": "Lata sleek morada con dibujo de batería, código QR y sello 'Coke STUDIO' · 'Win Epic Music Prizes'. Distinta de C15-R1."
    },

    # ─────────────────────────── C25 (derecha) ───────────────────────────
    {
        "id": "lata-125", "grid_pos": "C25-R1", "src": "IMG_4935.jpg", "box": [61.2, 5.2, 73.0, 19.5],
        "bed_pts": [(79.8, 44.5)], "brand": "Fanta", "name": "Fanta Berry / Frutos Rojos y Fresa (Morado-Rosa)",
        "variant": "Frutos del Bosque", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "Europa (EN)",
        "colors": ["morado", "rosa", "rojo"], "quantity": 1,
        "distinguishing_details": "Fondo fucsia-morado con fresa y frambuesas salpicando. Distinta de la Fanta Zero Frambuesa española (rosa claro)."
    },
    {
        "id": "lata-126", "grid_pos": "C25-R2", "src": "IMG_4935.jpg", "box": [60.2, 16.5, 74.2, 34.0],
        "bed_pts": [(80.2, 48.5)], "brand": "Fanta", "name": "Fanta Toronja / Grapefruit (EE. UU. / MX · 355 ml)",
        "variant": "Toronja", "edition": "Estándar", "format_type": "lata",
        "container": "Lata 355 ml (12 fl oz)", "volume_ml": 355, "country_lang": "EE. UU. / MX (ES/EN · 355 mL)",
        "colors": ["verde", "naranja", "blanco"], "quantity": 1,
        "distinguishing_details": "Verde oscuro con texto 'TORONJA · GRAPEFRUIT FLAVORED SODA', '100% Natural Flavors' y '12 FL OZ (355 mL)'."
    },
    {
        "id": "lata-127", "grid_pos": "C25-R4", "src": "IMG_4935.jpg", "box": [56.8, 49.0, 72.8, 67.2],
        "bed_pts": [(81.0, 58.0)], "brand": "Ballantine's", "name": "Ballantine's Finest & Cola (Polonia · 330 ml)",
        "variant": "Cóctel con whisky", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "Polonia / ES (PL/ES)",
        "colors": ["azul", "rojo", "blanco"], "quantity": 1,
        "distinguishing_details": "Lata azul marino y roja 'Ballantine's Blended Scotch Whisky & Cola · 330ml', texto lateral en polaco/español."
    },
    {
        "id": "lata-128", "grid_pos": "C25-R5", "src": "IMG_4935.jpg", "box": [55.2, 66.2, 73.8, 88.2],
        "bed_pts": [(81.5, 63.0)], "brand": "Fanta", "name": "Fanta Exotic / Frutas (Logo nuevo · Verde · 330 ml)",
        "variant": "Exotic", "edition": "Estándar", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "Reino Unido / EU (EN)",
        "colors": ["verde", "azul", "naranja"], "quantity": 1,
        "distinguishing_details": "Verde brillante con logo NUEVO azul FANTA (sin contorno blanco antiguo) y tabla nutricional '749kJ / 175kcal'. Distinta de lata-081."
    },
    {
        "id": "lata-129", "grid_pos": "C25-R6", "src": "IMG_4951.jpg", "box": [55.2, 61.5, 74.2, 86.5],
        "bed_pts": [(81.8, 74.5)], "brand": "Coca-Cola", "name": "Coca-Cola Sabor Original — ¡GOOOL! (Fútbol)",
        "variant": "Sabor Original", "edition": "Fútbol (¡Goool!)", "format_type": "lata",
        "container": "Lata estándar (330 ml)", "volume_ml": 330, "country_lang": "España (ES)",
        "colors": ["rojo", "negro", "blanco"], "quantity": 1,
        "distinguishing_details": "Lata roja con texto gigante '¡GOOOL!', balón de fútbol negro/blanco y código QR 'ESCANEA Y PODRÁS GANAR PREMIOS'."
    },
]
