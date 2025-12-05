#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from PIL import Image, ImageDraw, ImageFont
import os
import math

# Dimensioni dell'immagine
width = 1600
height = 900

# Crea un'immagine con sfondo gradiente
img = Image.new('RGB', (width, height), color='white')
draw = ImageDraw.Draw(img)

# Crea un gradiente di sfondo più elegante (blu/viola che richiama l'uguaglianza)
for y in range(height):
    # Gradiente più ricco da blu scuro a viola/blu
    progress = y / height
    r = int(25 + progress * 40)
    g = int(50 + progress * 80)
    b = int(100 + progress * 100)
    draw.line([(0, y), (width, y)], fill=(r, g, b))

# Testo da visualizzare
testo = "L'eguaglianza si pratica\ntutti i giorni dell'anno"

# Prova a usare un font di sistema, altrimenti usa il default
try:
    # Prova font più grandi e belli
    font_paths = [
        '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',
        '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',
        '/System/Library/Fonts/Helvetica.ttc',
    ]
    font = None
    font_size = 90
    for path in font_paths:
        if os.path.exists(path):
            try:
                font = ImageFont.truetype(path, font_size)
                break
            except:
                continue
    
    if font is None:
        # Usa il font di default
        font = ImageFont.load_default()
except:
    font = ImageFont.load_default()

# Dividi il testo in righe
righe = testo.split('\n')

# Calcola le dimensioni del testo per centrarlo
bboxes = [draw.textbbox((0, 0), riga, font=font) for riga in righe]
max_width = max([bbox[2] - bbox[0] for bbox in bboxes])
total_height = sum([bbox[3] - bbox[1] for bbox in bboxes]) + (len(righe) - 1) * 20

# Posizione iniziale (centrata)
start_y = (height - total_height) // 2
current_y = start_y

# Colore del testo (bianco per contrasto)
text_color = (255, 255, 255)

# Disegna ogni riga centrata con effetto ombra più pronunciato
for i, riga in enumerate(righe):
    bbox = draw.textbbox((0, 0), riga, font=font)
    text_width = bbox[2] - bbox[0]
    x = (width - text_width) // 2
    y = current_y
    
    # Aggiungi un'ombra più pronunciata per migliorare la leggibilità
    shadow_offset = 5
    for offset_x in range(-shadow_offset, shadow_offset + 1):
        for offset_y in range(-shadow_offset, shadow_offset + 1):
            if offset_x != 0 or offset_y != 0:
                draw.text((x + offset_x, y + offset_y), riga, font=font, fill=(0, 0, 0, 50))
    draw.text((x, y), riga, font=font, fill=text_color)
    
    current_y += (bbox[3] - bbox[1]) + 30

# Aggiungi un simbolo di uguaglianza decorativo più grande in basso
# Disegna due linee orizzontali (=) con bordi arrotondati
line_y1 = height - 120
line_y2 = height - 90
line_x_start = width // 2 - 150
line_x_end = width // 2 + 150
line_thickness = 6

# Disegna le linee con un effetto più elegante
for y_pos in [line_y1, line_y2]:
    draw.rectangle([line_x_start, y_pos, line_x_end, y_pos + line_thickness], fill=text_color)
    # Aggiungi un bordo sottile per profondità
    draw.rectangle([line_x_start - 1, y_pos - 1, line_x_end + 1, y_pos + line_thickness + 1], outline=(200, 200, 255, 100), width=1)

# Salva l'immagine
output_path = 'eguaglianza.png'
img.save(output_path, 'PNG', quality=95)
print(f"Immagine creata con successo: {output_path}")
