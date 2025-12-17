# -*- coding: utf-8 -*-
import os
import fitz  # PyMuPDF

# Paths
project_path = r'c:\Users\Victu\OneDrive\Desktop\Ai関連\hp_development\projects\hp\Usen関連\USEN-PAY'
pdf_path = r'C:\Users\Victu\OneDrive\Desktop\20251209送付\（クイックイノベーション株式会社様）【提案書】代理店トスアップ運用_202512_ver.1.2.pdf'
images_path = os.path.join(project_path, 'images')

# Create images folder if not exists
os.makedirs(images_path, exist_ok=True)

# Open PDF
print("Converting PDF to images...")
doc = fitz.open(pdf_path)

base_name = "（クイックイノベーション株式会社様）【提案書】代理店トスアップ運用_202512_ver.1.2"

# Convert pages 2, 6, 7, 8, 9, 10, 11 (0-indexed: 1, 5, 6, 7, 8, 9, 10)
pages_to_convert = [1, 5, 6, 7, 8, 9, 10]  # Page 2, 6, 7, 8, 9, 10, 11

for i, page_num in enumerate(pages_to_convert):
    page = doc[page_num]

    # Render page to image with high resolution (2x zoom)
    mat = fitz.Matrix(2, 2)  # 2x zoom for better quality
    pix = page.get_pixmap(matrix=mat)

    # Save image
    page_num_str = str(i + 1).zfill(4)
    output_path = os.path.join(images_path, f'{base_name}_page-{page_num_str}.jpg')
    pix.save(output_path)
    print(f"Saved page {page_num + 1}: {output_path}")

doc.close()
print(f"\nTotal pages converted: {len(pages_to_convert)}")
