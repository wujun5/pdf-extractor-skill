#!/usr/bin/env python3
"""
PDF Extractor Skill - 集成三种PDF处理方法
支持文本提取、图片转换和OCR识别
"""

import sys
import os
import time
import argparse
from pathlib import Path


# ============================================================================
# 文本提取模块 (基于 pdfminer.six)
# ============================================================================
try:
    from pdfminer.high_level import extract_text
    from pdfminer.pdfinterp import PDFResourceManager, PDFPageInterpreter
    from pdfminer.pdfpage import PDFPage
    from pdfminer.converter import TextConverter
    from pdfminer.layout import LAParams
    from pdfminer.pdfparser import PDFParser
    from pdfminer.pdfdocument import PDFDocument
    from io import StringIO
    PDFMINER_AVAILABLE = True
except ImportError:
    PDFMINER_AVAILABLE = False
    print("⚠️  pdfminer.six 未安装: pip install pdfminer.six")


# ============================================================================
# 图片转换模块 (基于 PyMuPDF)
# ============================================================================
try:
    import fitz  # PyMuPDF
    PYMUPDF_AVAILABLE = True
except ImportError:
    PYMUPDF_AVAILABLE = False
    print("⚠️  PyMuPDF 未安装: pip install PyMuPDF")


try:
    from PIL import Image
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False
    print("⚠️  Pillow 未安装: pip install Pillow")


# ============================================================================
# OCR识别模块 (基于 Tesseract OCR)
# ============================================================================
try:
    import pytesseract
    TESSERACT_AVAILABLE = True
    try:
        pytesseract.get_tesseract_version()
        TESSERACT_VERSION = pytesseract.get_tesseract_version()
    except:
        TESSERACT_VERSION = None
except ImportError:
    TESSERACT_AVAILABLE = False
    TESSERACT_VERSION = None
    print("⚠️  pytesseract 未安装: pip install pytesseract")


# ============================================================================
# 文本提取函数
# ============================================================================
def check_pdf_pages(pdf_path):
    """检查PDF页数"""
    if not PDFMINER_AVAILABLE:
        return None
    try:
        with open(pdf_path, 'rb') as fp:
            parser = PDFParser(fp)
            document = PDFDocument(parser)
            return len(list(PDFPage.create_pages(document)))
    except Exception as e:
        print(f"❌ 检查页数失败: {str(e)}")
        return None


def extract_text_from_pdf(pdf_path, max_pages=None):
    """使用pdfminer提取文本"""
    if not PDFMINER_AVAILABLE:
        return None

    try:
        if max_pages:
            text = extract_text(pdf_path, maxpages=max_pages)
        else:
            text = extract_text(pdf_path)

        return text
    except Exception as e:
        print(f"❌ 文本提取失败: {str(e)}")
        return None


def extract_text_with_layout(pdf_path, max_pages=None):
    """使用LAParams提取文本（保持布局）"""
    if not PDFMINER_AVAILABLE:
        return None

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
        print(f"❌ 布局提取失败: {str(e)}")
        return None


# ============================================================================
# 图片转换函数
# ============================================================================
def convert_pdf_to_images(pdf_path, output_dir, pages_to_convert=5):
    """将PDF页面转换为图片"""
    if not PYMUPDF_AVAILABLE:
        print("❌ PyMuPDF 未安装")
        return False

    if not PIL_AVAILABLE:
        print("❌ Pillow 未安装")
        return False

    os.makedirs(output_dir, exist_ok=True)

    try:
        pdf_document = fitz.open(pdf_path)
        total_pages = len(pdf_document)
        print(f"📄 PDF总页数: {total_pages}")

        if pages_to_convert > total_pages:
            pages_to_convert = total_pages

        image_files = []

        for page_num in range(pages_to_convert):
            print(f"🖼️  转换第 {page_num + 1}/{pages_to_convert} 页...")

            page = pdf_document.load_page(page_num)
            mat = fitz.Matrix(2.0, 2.0)  # 2x缩放
            pix = page.get_pixmap(matrix=mat)

            image_filename = f"page_{page_num + 1:03d}.png"
            image_path = os.path.join(output_dir, image_filename)
            pix.save(image_path)
            print(f"   ✅ 保存: {image_path} ({pix.width}x{pix.height})")

            image_files.append(image_path)

        pdf_document.close()
        print(f"\n✅ 图片转换完成! 共 {len(image_files)} 张图片")
        return image_files

    except Exception as e:
        print(f"❌ 图片转换失败: {str(e)}")
        return False


# ============================================================================
# OCR识别函数
# ============================================================================
def convert_pdf_to_images_and_ocr(pdf_path, output_path, pages_to_process=5):
    """将PDF转为图片并进行OCR识别"""
    if not PYMUPDF_AVAILABLE:
        print("❌ PyMuPDF 未安装")
        return False

    if not PIL_AVAILABLE:
        print("❌ Pillow 未安装")
        return False

    if not TESSERACT_AVAILABLE:
        print("❌ Tesseract OCR 未安装或未配置")
        print("   安装 Tesseract: https://github.com/UB-Mannheim/tesseract/wiki")
        return False

    try:
        pdf_document = fitz.open(pdf_path)
        total_pages = len(pdf_document)
        print(f"📄 PDF总页数: {total_pages}")
        print(f"🔧 Tesseract版本: {TESSERACT_VERSION}")

        if pages_to_process > total_pages:
            pages_to_process = total_pages

        extracted_text = []

        for page_num in range(min(pages_to_process, total_pages)):
            print(f"🔄 OCR处理第 {page_num + 1}/{pages_to_process} 页...")

            page = pdf_document.load_page(page_num)

            mat = fitz.Matrix(2.0, 2.0)
            pix = page.get_pixmap(matrix=mat)

            img_data = pix.tobytes("png")
            img = Image.open(__import__('io').BytesIO(img_data))

            try:
                # 支持中英文识别
                text = pytesseract.image_to_string(img, lang='eng+chi_sim')
                extracted_text.append(f"\n{'='*50}\n")
                extracted_text.append(f"--- PAGE {page_num + 1} ---\n")
                extracted_text.append(f"{'='*50}\n")
                extracted_text.append(text)
                print(f"   ✅ 提取 {len(text)} 个字符")
            except Exception as e:
                print(f"   ❌ OCR失败: {str(e)}")
                extracted_text.append(f"\n{'='*50}\n")
                extracted_text.append(f"--- PAGE {page_num + 1} ---\n")
                extracted_text.append(f"{'='*50}\n")
                extracted_text.append(f"[OCR Error: {str(e)}]\n")

        pdf_document.close()

        full_text = "".join(extracted_text)

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(full_text)

        print(f"\n✅ OCR处理完成! 总字符数: {len(full_text)}")
        print(f"💾 结果保存到: {output_path}")
        return True

    except Exception as e:
        print(f"❌ OCR处理失败: {str(e)}")
        return False


# ============================================================================
# 自动模式（智能选择处理方法）
# ============================================================================
def auto_extract(pdf_path, output_path, max_pages=10):
    """自动模式：智能选择最佳处理方法"""
    print(f"🚀 自动模式处理 PDF: {pdf_path}")
    print(f"📊 预处理前 {max_pages} 页...")

    # 检查PDF页数
    total_pages = check_pdf_pages(pdf_path)
    if total_pages:
        print(f"📄 PDF总页数: {total_pages}")
        if max_pages > total_pages:
            max_pages = total_pages

    # 尝试文本提取
    print("\n📖 第一步：尝试文本提取...")
    text = extract_text_from_pdf(pdf_path, max_pages)

    if text and len(text.strip()) > 0:
        print(f"✅ 文本提取成功! 提取字符数: {len(text)}")
        save_text(text, output_path)
        return True
    else:
        print("⚠️  文本提取失败或返回空内容")
        print("🖼️  第二步：尝试图片转换和OCR...")

        # 转换为图片并OCR
        if PYMUPDF_AVAILABLE:
            temp_dir = os.path.join(os.path.dirname(output_path), "temp_images")
            image_files = convert_pdf_to_images(pdf_path, temp_dir, max_pages)

            if image_files:
                ocr_success = convert_pdf_to_images_and_ocr(
                    pdf_path, output_path, max_pages
                )
                if ocr_success:
                    print("✅ 自动模式完成: 使用OCR处理")
                    return True

        print("❌ 所有方法都失败了")
        return False


# ============================================================================
# 通用函数
# ============================================================================
def save_text(text, output_path):
    """保存文本到文件"""
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(text)
        print(f"💾 结果保存到: {output_path}")
        return True
    except Exception as e:
        print(f"❌ 保存失败: {str(e)}")
        return False


def print_banner():
    """打印横幅"""
    banner = """
╔══════════════════════════════════════════════════════════╗
║                                                        ║
║         PDF Extractor Skill - v1.0.0                   ║
║    集成文本提取、图片转换、OCR识别三种方法             ║
║                                                        ║
╚══════════════════════════════════════════════════════════╝
"""
    print(banner)


# ============================================================================
# 主函数
# ============================================================================
def main():
    print_banner()

    # 检查依赖
    print("🔍 检查依赖...")
    if not PDFMINER_AVAILABLE:
        print("⚠️  pdfminer.six 未安装，文本提取功能不可用")
    if not PYMUPDF_AVAILABLE:
        print("⚠️  PyMuPDF 未安装，图片转换功能不可用")
    if not PIL_AVAILABLE:
        print("⚠️  Pillow 未安装，图片处理功能不可用")
    if not TESSERACT_AVAILABLE:
        print("⚠️  pytesseract 未安装，OCR功能不可用")

    # 解析参数
    parser = argparse.ArgumentParser(
        description="PDF提取工具 - 集成三种处理方法",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例用法:
  python pdf_processor.py extract input.pdf output.txt 5
  python pdf_processor.py images input.pdf ./images 3
  python pdf_processor.py ocr input.pdf output.txt 10
  python pdf_processor.py auto input.pdf output.txt
        """
    )

    subparsers = parser.add_subparsers(dest='command', help='命令')

    # 文本提取命令
    extract_parser = subparsers.add_parser(
        'extract', help='提取文本 (适用于文本型PDF)'
    )
    extract_parser.add_argument('pdf_path', help='PDF文件路径')
    extract_parser.add_argument('-o', '--output', help='输出文件路径')
    extract_parser.add_argument('-n', '--pages', type=int, default=10,
                                help='最大处理页数')

    # 图片转换命令
    images_parser = subparsers.add_parser(
        'images', help='转换为图片'
    )
    images_parser.add_argument('pdf_path', help='PDF文件路径')
    images_parser.add_argument('-d', '--dir', help='输出目录')
    images_parser.add_argument('-n', '--pages', type=int, default=5,
                                help='转换页数')

    # OCR识别命令
    ocr_parser = subparsers.add_parser(
        'ocr', help='OCR识别 (适用于扫描件PDF)'
    )
    ocr_parser.add_argument('pdf_path', help='PDF文件路径')
    ocr_parser.add_argument('-o', '--output', help='输出文件路径')
    ocr_parser.add_argument('-n', '--pages', type=int, default=5,
                            help='处理页数')

    # 自动模式命令
    auto_parser = subparsers.add_parser(
        'auto', help='自动模式 (智能选择处理方法)'
    )
    auto_parser.add_argument('pdf_path', help='PDF文件路径')
    auto_parser.add_argument('-o', '--output', help='输出文件路径')
    auto_parser.add_argument('-n', '--pages', type=int, default=10,
                             help='最大处理页数')

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    # 执行命令
    start_time = time.time()

    try:
        if args.command == 'extract':
            pdf_path = args.pdf_path
            output_path = args.output
            max_pages = args.pages

            if not output_path:
                base_name = Path(pdf_path).stem
                output_path = f"./{base_name}_extracted.txt"

            print(f"📝 命令: 文本提取")
            print(f"📄 PDF: {pdf_path}")
            print(f"📤 输出: {output_path}")
            print(f"📚 处理页数: {max_pages}")

            text = extract_text_from_pdf(pdf_path, max_pages)
            if text and len(text.strip()) > 0:
                save_text(text, output_path)
            else:
                print("⚠️  文本提取返回空内容")
                print("💡 提示: 如果是扫描件，请使用 'ocr' 或 'auto' 模式")

        elif args.command == 'images':
            pdf_path = args.pdf_path
            output_dir = args.dir
            pages_to_convert = args.pages

            if not output_dir:
                base_name = Path(pdf_path).stem
                output_dir = f"./{base_name}_images"

            print(f"🖼️  命令: 图片转换")
            print(f"📄 PDF: {pdf_path}")
            print(f"📁 输出目录: {output_dir}")
            print(f"📚 转换页数: {pages_to_convert}")

            convert_pdf_to_images(pdf_path, output_dir, pages_to_convert)

        elif args.command == 'ocr':
            pdf_path = args.pdf_path
            output_path = args.output
            pages_to_process = args.pages

            if not output_path:
                base_name = Path(pdf_path).stem
                output_path = f"./{base_name}_ocr_result.txt"

            print(f"🔄 命令: OCR识别")
            print(f"📄 PDF: {pdf_path}")
            print(f"📤 输出: {output_path}")
            print(f"📚 处理页数: {pages_to_process}")

            convert_pdf_to_images_and_ocr(pdf_path, output_path, pages_to_process)

        elif args.command == 'auto':
            pdf_path = args.pdf_path
            output_path = args.output
            max_pages = args.pages

            if not output_path:
                base_name = Path(pdf_path).stem
                output_path = f"./{base_name}_extracted.txt"

            print(f"🚀 命令: 自动模式")
            print(f"📄 PDF: {pdf_path}")
            print(f"📤 输出: {output_path}")
            print(f"📚 处理页数: {max_pages}")

            auto_extract(pdf_path, output_path, max_pages)

        # 计算耗时
        elapsed_time = time.time() - start_time
        print(f"\n⏱️  总耗时: {elapsed_time:.2f} 秒")

    except KeyboardInterrupt:
        print("\n\n❌ 用户中断")
    except Exception as e:
        print(f"\n\n❌ 错误: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
