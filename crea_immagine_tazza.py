#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script per creare un'immagine con la frase per la stampa su tazze
"""

from PIL import Image, ImageDraw, ImageFont
import os

def crea_immagine_frase():
    # Testo da stampare
    frase = "L'eguaglianza si pratica tutti i giorni dell'anno"
    
    # Dimensioni immagine (alta risoluzione per stampa)
    # Formato adatto per tazze: 3000x3000 px (quadrato) o 3000x2000 px
    larghezza = 3000
    altezza = 3000
    
    # Crea immagine con sfondo bianco
    img = Image.new('RGB', (larghezza, altezza), color='white')
    draw = ImageDraw.Draw(img)
    
    # Prova a caricare un font, altrimenti usa quello di default
    try:
        # Prova font di sistema (Linux)
        font_paths = [
            '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',
            '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',
            '/System/Library/Fonts/Helvetica.ttc',  # macOS
            'C:/Windows/Fonts/arial.ttf',  # Windows
        ]
        font = None
        for path in font_paths:
            if os.path.exists(path):
                try:
                    font = ImageFont.truetype(path, 120)
                    break
                except:
                    continue
        
        if font is None:
            # Usa font di default
            font = ImageFont.load_default()
    except:
        font = ImageFont.load_default()
    
    # Dividi la frase in righe se necessario
    # Calcola la larghezza del testo
    words = frase.split()
    lines = []
    current_line = []
    
    for word in words:
        test_line = ' '.join(current_line + [word])
        # Stima larghezza (approssimativa)
        bbox = draw.textbbox((0, 0), test_line, font=font)
        text_width = bbox[2] - bbox[0]
        
        if text_width < larghezza - 200:  # Margine di 100px per lato
            current_line.append(word)
        else:
            if current_line:
                lines.append(' '.join(current_line))
            current_line = [word]
    
    if current_line:
        lines.append(' '.join(current_line))
    
    # Calcola altezza totale del testo
    line_height = 150
    total_text_height = len(lines) * line_height
    
    # Posizione verticale centrata
    y_start = (altezza - total_text_height) // 2
    
    # Disegna ogni riga centrata
    for i, line in enumerate(lines):
        bbox = draw.textbbox((0, 0), line, font=font)
        text_width = bbox[2] - bbox[0]
        x = (larghezza - text_width) // 2
        y = y_start + i * line_height
        
        # Disegna il testo in nero
        draw.text((x, y), line, fill='black', font=font)
    
    # Salva l'immagine
    output_file = 'eguaglianza_tazza.png'
    img.save(output_file, 'PNG', quality=95, dpi=(300, 300))
    print(f"Immagine creata: {output_file}")
    print(f"Dimensioni: {larghezza}x{altezza} px")
    print(f"Risoluzione: 300 DPI (adatta per stampa)")
    
    return output_file

if __name__ == '__main__':
    crea_immagine_frase()
