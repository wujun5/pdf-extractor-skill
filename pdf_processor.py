#!/usr/bin/env python3
"""
PDF Extractor - 集成三种PDF处理方法的统一工具
支持文本提取、图片转换和OCR识别
"""

import sys
import os
import argparse
from pdf_text_extractor import extract_text_from_pdf, extract_text_with_layout, check_pdf_pages
from pdf_to_image import convert_pdf_pages_to_images
from pdf_ocr_processor import convert_pdf_to_images_and_ocr


def print_banner():
    """打印Banner"""
    print("""
╔════════════════════════════════════════════════════════════╗
║           PDF Extractor v1.0 - 集成PDF处理工具              ║
║              支持文本提取、图片转换、OCR识别                ║
╚════════════════════════════════════════════════════════════╝
    """)


def auto_process(pdf_path, output_path=None, max_pages=10):
    """
    自动模式：智能选择处理方法
    """
    print_banner()
    print(f"📄 处理模式: 自动选择")
    print(f"📁 PDF文件: {pdf_path}")
    print(f"📊 最大页数: {max_pages}")
    print("-" * 60)

    # 检查PDF页数
    total_pages = check_pdf_pages(pdf_path)
    print(f"📄 总页数: {total_pages}")

    if output_path is None:
        base_name = os.path.splitext(os.path.basename(pdf_path))[0]
        output_path = f"./{base_name}_extracted.txt"

    if max_pages > total_pages:
        max_pages = total_pages

    # 尝试文本提取
    print("\n🔍 尝试文本提取...")
    text = extract_text_from_pdf(pdf_path, max_pages)

    if text and len(text.strip()) > 0:
        print(f"✅ 文本提取成功！提取字符数: {len(text)}")
        print(f"💾 结果保存到: {output_path}")
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(text)
        return True
    else:
        print("⚠️ 文本提取失败或返回空内容")
        print("🔄 尝试OCR模式...")
        return ocr_process(pdf_path, output_path, max_pages)


def extract_mode(pdf_path, output_path=None, max_pages=10):
    """
    强制文本提取模式
    """
    print_banner()
    print(f"📄 处理模式: 文本提取")
    print(f"📁 PDF文件: {pdf_path}")
    print(f"📊 最大页数: {max_pages}")
    print("-" * 60)

    # 检查PDF页数
    total_pages = check_pdf_pages(pdf_path)
    print(f"📄 总页数: {total_pages}")

    if max_pages > total_pages:
        max_pages = total_pages

    if output_path is None:
        base_name = os.path.splitext(os.path.basename(pdf_path))[0]
        output_path = f"./{base_name}_extracted.txt"

    print("\n🔍 提取文本...")
    text = extract_text_from_pdf(pdf_path, max_pages)

    if text and len(text.strip()) > 0:
        print(f"✅ 文本提取成功！提取字符数: {len(text)}")
        print(f"💾 结果保存到: {output_path}")
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(text)
        return True
    else:
        print("❌ 文本提取失败或返回空内容")
        print("\n💡 提示: 这是扫描件PDF，请使用 'ocr' 模式进行识别")
        return False


def images_mode(pdf_path, output_dir=None, pages_to_convert=5):
    """
    强制图片转换模式
    """
    print_banner()
    print(f"🖼️  处理模式: 图片转换")
    print(f"📁 PDF文件: {pdf_path}")
    print(f"📊 转换页数: {pages_to_convert}")
    print("-" * 60)

    # 检查PDF页数
    total_pages = check_pdf_pages(pdf_path)
    print(f"📄 总页数: {total_pages}")

    if pages_to_convert > total_pages:
        pages_to_convert = total_pages

    if output_dir is None:
        base_name = os.path.splitext(os.path.basename(pdf_path))[0]
        output_dir = f"./{base_name}_images"

    print(f"💾 图片保存到: {output_dir}")
    print("\n🔄 转换中...")
    success = convert_pdf_pages_to_images(pdf_path, output_dir, pages_to_convert)

    if success:
        print(f"\n✅ 转换完成！共 {pages_to_convert} 页")
    else:
        print("\n❌ 转换失败")

    return success


def ocr_process(pdf_path, output_path=None, pages_to_process=5):
    """
    OCR识别模式
    """
    print_banner()
    print(f"🔍 处理模式: OCR识别")
    print(f"📁 PDF文件: {pdf_path}")
    print(f"📊 处理页数: {pages_to_process}")
    print("-" * 60)

    # 检查PDF页数
    total_pages = check_pdf_pages(pdf_path)
    print(f"📄 总页数: {total_pages}")

    if pages_to_process > total_pages:
        pages_to_process = total_pages

    if output_path is None:
        base_name = os.path.splitext(os.path.basename(pdf_path))[0]
        output_path = f"./{base_name}_ocr_result.txt"

    print(f"💾 OCR结果保存到: {output_path}")
    print("\n🔄 OCR识别中...")

    success = convert_pdf_to_images_and_ocr(pdf_path, output_path, pages_to_process)

    if success:
        # 读取并显示统计信息
        with open(output_path, 'r', encoding='utf-8') as f:
            content = f.read()
        print(f"\n✅ OCR识别完成！总字符数: {len(content)}")
    else:
        print("\n❌ OCR识别失败")

    return success


def main():
    parser = argparse.ArgumentParser(
        description='PDF Extractor - 集成三种PDF处理方法',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用示例:
  # 自动模式（推荐）
  python pdf_processor.py auto input.pdf output.txt 10

  # 强制文本提取
  python pdf_processor.py extract input.pdf output.txt 5

  # 强制图片转换
  python pdf_processor.py images input.pdf ./output_images 5

  # 强制OCR识别
  python pdf_processor.py ocr input.pdf output.txt 5
        """
    )

    parser.add_argument('mode', choices=['auto', 'extract', 'images', 'ocr'],
                        help='处理模式: auto(自动), extract(文本), images(图片), ocr(OCR)')
    parser.add_argument('pdf_path', help='PDF文件路径')
    parser.add_argument('output', nargs='?', help='输出文件或目录（可选）')
    parser.add_argument('--pages', type=int, default=5,
                        help='处理页数（默认: 5）')

    args = parser.parse_args()

    # 检查PDF文件是否存在
    if not os.path.exists(args.pdf_path):
        print(f"❌ 错误: PDF文件不存在: {args.pdf_path}")
        sys.exit(1)

    # 根据模式调用相应函数
    success = False

    if args.mode == 'auto':
        success = auto_process(args.pdf_path, args.output, args.pages)
    elif args.mode == 'extract':
        success = extract_mode(args.pdf_path, args.output, args.pages)
    elif args.mode == 'images':
        success = images_mode(args.pdf_path, args.output, args.pages)
    elif args.mode == 'oocr':
        success = ocr_process(args.pdf_path, args.output, args.pages)

    # 退出码
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
