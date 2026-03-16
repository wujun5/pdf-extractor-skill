#!/usr/bin/env python3
"""
PDF Text Extractor for scanned documents
Uses pdfminer to extract text from PDF files
"""

import sys
from pdfminer.high_level import extract_text
from pdfminer.pdfinterp import PDFResourceManager, PDFPageInterpreter
from pdfminer.pdfpage import PDFPage
from pdfminer.converter import TextConverter
from pdfminer.layout import LAParams
from pdfminer.pdfparser import PDFParser
from pdfminer.pdfdocument import PDFDocument
from io import StringIO
import os


def check_pdf_pages(pdf_path):
    """Check number of pages in PDF"""
    try:
        with open(pdf_path, 'rb') as fp:
            parser = PDFParser(fp)
            document = PDFDocument(parser)
            return len(list(PDFPage.create_pages(document)))
    except Exception as e:
        print(f"Error checking pages: {str(e)}")
        return 0


def extract_text_from_pdf(pdf_path, max_pages=None):
    """
    Extract text from PDF using pdfminer
    :param pdf_path: Path to the PDF file
    :param max_pages: Maximum number of pages to process (None for all pages)
    :return: Extracted text
    """
    try:
        # For testing purposes, let's extract text from the first few pages
        if max_pages:
            text = extract_text(pdf_path, maxpages=max_pages)
        else:
            text = extract_text(pdf_path)
        
        return text
    except Exception as e:
        print(f"Error extracting text: {str(e)}")
        return None


def extract_text_with_layout(pdf_path, max_pages=None):
    """
    Alternative method using LAParams for better layout preservation
    """
    try:
        resource_manager = PDFResourceManager()
        fake_file_handle = StringIO()
        converter = TextConverter(resource_manager, fake_file_handle, laparams=LAParams())
        page_interpreter = PDFPageInterpreter(resource_manager, converter)
        
        with open(pdf_path, 'rb') as fh:
            parser = PDFParser(fh)
            document = PDFDocument(parser)
            
            pages = PDFPage.create_pages(document)
            if max_pages:
                pages = list(pages)[:max_pages]
                
            for page in pages:
                page_interpreter.process_page(page)
                
        text = fake_file_handle.getvalue()
        
        converter.close()
        fake_file_handle.close()
        
        return text
    except Exception as e:
        print(f"Error in layout extraction: {str(e)}")
        return None


def save_extracted_text(text, output_path):
    """Save extracted text to a file"""
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(text)
        print(f"Text saved to {output_path}")
        return True
    except Exception as e:
        print(f"Error saving text: {str(e)}")
        return False


def main():
    if len(sys.argv) < 2:
        print("Usage: python pdf_text_extractor.py <pdf_file_path> [output_file] [max_pages]")
        return
    
    pdf_path = sys.argv[1]
    
    # Set output path
    if len(sys.argv) > 2:
        output_path = sys.argv[2]
    else:
        base_name = os.path.splitext(os.path.basename(pdf_path))[0]
        output_path = f"./{base_name}_extracted.txt"
    
    # Set max pages
    max_pages = int(sys.argv[3]) if len(sys.argv) > 3 else 10  # Default to first 10 pages for testing
    
    print(f"Processing PDF: {pdf_path}")
    print(f"Output will be saved to: {output_path}")
    print(f"Processing first {max_pages} pages...")
    
    # Check number of pages
    total_pages = check_pdf_pages(pdf_path)
    print(f"Total pages in PDF: {total_pages}")
    
    if max_pages > total_pages:
        max_pages = total_pages
        
    # Try basic extraction first
    print("\nTrying basic text extraction...")
    text = extract_text_from_pdf(pdf_path, max_pages)
    
    if text and len(text.strip()) > 0:
        print(f"Basic extraction successful, got {len(text)} characters")
        save_extracted_text(text, output_path)
        return
    else:
        print("Basic extraction failed or returned empty text, trying layout-preserving method...")
        text = extract_text_with_layout(pdf_path, max_pages)
        
        if text and len(text.strip()) > 0:
            print(f"Layout extraction successful, got {len(text)} characters")
            save_extracted_text(text, output_path)
            return
        else:
            print("Both methods failed to extract meaningful text.")
            print("This likely indicates a scanned PDF that requires OCR processing.")
            
            # Still save empty result to indicate processing was attempted
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(f"Extraction attempted on {pdf_path}\n")
                f.write(f"Total pages: {total_pages}\n")
                f.write(f"Pages processed: {max_pages}\n")
                f.write("Result: No text could be extracted - likely a scanned document requiring OCR.\n")


if __name__ == "__main__":
    main()