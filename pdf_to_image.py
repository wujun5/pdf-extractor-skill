#!/usr/bin/env python3
"""
Simple script to convert PDF pages to images using PyMuPDF
"""

import sys
import os
import fitz  # PyMuPDF
from PIL import Image
import io


def convert_pdf_pages_to_images(pdf_path, output_dir, pages_to_convert=5):
    """
    Convert specified number of PDF pages to images
    :param pdf_path: Path to the PDF file
    :param output_dir: Directory to save the images
    :param pages_to_convert: Number of pages to convert (default 5)
    """
    
    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)
    
    # Open the PDF
    pdf_document = fitz.open(pdf_path)
    total_pages = len(pdf_document)
    
    print(f"Total pages in PDF: {total_pages}")
    
    if pages_to_convert > total_pages:
        pages_to_convert = total_pages
    
    for page_num in range(pages_to_convert):
        print(f"Converting page {page_num + 1}/{pages_to_convert}...")
        
        page = pdf_document.load_page(page_num)
        
        # Create a high-resolution image of the page
        mat = fitz.Matrix(2.0, 2.0)  # 2x zoom for better quality
        pix = page.get_pixmap(matrix=mat)
        
        # Save as PNG image
        image_filename = f"page_{page_num + 1:03d}.png"
        image_path = os.path.join(output_dir, image_filename)
        
        pix.save(image_path)
        print(f"  Saved: {image_path} ({pix.width}x{pix.height})")
    
    pdf_document.close()
    print(f"\nConversion completed. Images saved to: {output_dir}")


def main():
    if len(sys.argv) < 2:
        print("Usage: python pdf_to_image.py <pdf_file_path> [output_directory] [pages_to_convert]")
        print("Example: python pdf_to_image.py input.pdf ./output_images 5")
        return
    
    pdf_path = sys.argv[1]
    
    # Set output directory
    if len(sys.argv) > 2:
        output_dir = sys.argv[2]
    else:
        base_name = os.path.splitext(os.path.basename(pdf_path))[0]
        output_dir = f"./{base_name}_images"
    
    # Set number of pages to convert
    pages_to_convert = int(sys.argv[3]) if len(sys.argv) > 3 else 5  # Default to first 5 pages
    
    print(f"Converting PDF: {pdf_path}")
    print(f"Images will be saved to: {output_dir}")
    print(f"Converting first {pages_to_convert} pages...")
    
    # Check if PyMuPDF is available
    try:
        import fitz
    except ImportError:
        print("PyMuPDF (fitz) is not available")
        return
    
    convert_pdf_pages_to_images(pdf_path, output_dir, pages_to_convert)
    

if __name__ == "__main__":
    main()