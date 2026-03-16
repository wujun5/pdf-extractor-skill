#!/usr/bin/env python3
"""
PDF OCR Processor for scanned documents
Uses PyMuPDF (fitz) to extract images from PDF and pytesseract for OCR
"""

import sys
import os
import fitz  # PyMuPDF
from PIL import Image
import pytesseract
import io


def convert_pdf_to_images_and_ocr(pdf_path, output_path, pages_to_process=5):
    """
    Convert PDF pages to images and perform OCR
    :param pdf_path: Path to the PDF file
    :param output_path: Path to save the extracted text
    :param pages_to_process: Number of pages to process (default 5 for testing)
    """
    
    # Check if tesseract is available
    try:
        pytesseract.get_tesseract_version()
    except:
        print("Tesseract is not installed or not in PATH")
        return False
    
    # Open the PDF
    pdf_document = fitz.open(pdf_path)
    
    total_pages = len(pdf_document)
    print(f"Total pages in PDF: {total_pages}")
    
    if pages_to_process > total_pages:
        pages_to_process = total_pages
    
    extracted_text = []
    
    for page_num in range(min(pages_to_process, total_pages)):
        print(f"Processing page {page_num + 1}/{pages_to_process}...")
        
        page = pdf_document.load_page(page_num)
        
        # Get page as image
        mat = fitz.Matrix(2.0, 2.0)  # 2x zoom for better OCR quality
        pix = page.get_pixmap(matrix=mat)
        
        # Convert to PIL Image
        img_data = pix.tobytes("png")
        img = Image.open(io.BytesIO(img_data))
        
        # Perform OCR
        try:
            text = pytesseract.image_to_string(img, lang='eng+chi_sim')
            extracted_text.append(f"\n--- PAGE {page_num + 1} ---\n")
            extracted_text.append(text)
            print(f"  Extracted {len(text)} characters from page {page_num + 1}")
        except Exception as e:
            print(f"  Error processing page {page_num + 1}: {str(e)}")
            extracted_text.append(f"\n--- PAGE {page_num + 1} ---\n")
            extracted_text.append(f"[OCR Error: {str(e)}]\n")
    
    pdf_document.close()
    
    # Save extracted text
    full_text = "".join(extracted_text)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(full_text)
    
    print(f"\nOCR completed. Total extracted characters: {len(full_text)}")
    print(f"Results saved to: {output_path}")
    
    return True


def main():
    if len(sys.argv) < 2:
        print("Usage: python pdf_ocr_processor.py <pdf_file_path> [output_file] [pages_to_process]")
        print("Example: python pdf_ocr_processor.py input.pdf output.txt 5")
        return
    
    pdf_path = sys.argv[1]
    
    # Set output path
    if len(sys.argv) > 2:
        output_path = sys.argv[2]
    else:
        base_name = os.path.splitext(os.path.basename(pdf_path))[0]
        output_path = f"./{base_name}_ocr_result.txt"
    
    # Set number of pages to process
    pages_to_process = int(sys.argv[3]) if len(sys.argv) > 3 else 5  # Default to first 5 pages
    
    print(f"Processing PDF: {pdf_path}")
    print(f"Output will be saved to: {output_path}")
    print(f"Processing first {pages_to_process} pages...")
    
    # Check if PyMuPDF is available
    try:
        import fitz
    except ImportError:
        print("PyMuPDF (fitz) is not installed. Installing...")
        os.system("pip install PyMuPDF")
        try:
            import fitz
        except ImportError:
            print("Failed to install or import PyMuPDF")
            return
    
    success = convert_pdf_to_images_and_ocr(pdf_path, output_path, pages_to_process)
    
    if success:
        print("OCR processing completed successfully!")
    else:
        print("OCR processing failed!")


if __name__ == "__main__":
    main()