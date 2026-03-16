# PDF Extractor Skill

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

集成三种PDF处理方法的统一Skill，支持文本提取、图片转换和OCR识别。

## 🌟 功能特性

- ✅ **文本提取**: 从文本型PDF中提取可编辑文本
- ✅ **图片转换**: 将PDF页面转换为高质量PNG图片
- ✅ **OCR识别**: 对扫描件PDF进行文字识别（支持中英文）
- ✅ **自动模式**: 智能选择最佳处理方法
- ✅ **中英文支持**: 完整的中英文混合识别

## 📦 快速开始

### 安装依赖

#### Python库
```bash
pip install pdfminer.six PyMuPDF Pillow pytesseract
```

#### 系统依赖（OCR需要）
**Linux (Debian/Ubuntu)**:
```bash
apt-get install tesseract-ocr
apt-get install tesseract-ocr-chi-sim
```

**macOS**:
```bash
brew install tesseract
```

**Windows**:
下载安装包: https://github.com/UB-Mannheim/tesseract/wiki

## 🚀 使用方法

### 1. 自动模式（推荐）

```bash
python pdf_processor.py auto <pdf_file_path> [output_file] [max_pages]
```

**示例**:
```bash
python pdf_processor.py auto input.pdf output.txt 10
```

自动模式会：
1. 首先尝试文本提取
2. 如果失败，自动转为OCR模式
3. 返回最佳结果

### 2. 强制文本提取

```bash
python pdf_processor.py extract <pdf_file_path> [output_file] [max_pages]
```

适用于：文本型PDF（非扫描件）

### 3. 强制图片转换

```bash
python pdf_processor.py images <pdf_file_path> [output_dir] [pages_to_convert]
```

适用于：需要保留PDF视觉效果

### 4. 强制OCR识别

```bash
python pdf_processor.py ocr <pdf_file_path> [output_file] [pages_to_process]
```

适用于：扫描件PDF、图片型PDF

## 📊 输出示例

```
╔════════════════════════════════════════════════════════════╗
║           PDF Extractor v1.0 - 集成PDF处理工具              ║
║              支持文本提取、图片转换、OCR识别                ║
╚════════════════════════════════════════════════════════════╝

📄 处理模式: 自动选择
📁 PDF文件: document.pdf
📊 最大页数: 10
------------------------------------------------------------
📄 总页数: 50

🔍 尝试文本提取...
✅ 文本提取成功！提取字符数: 12580
💾 结果保存到: ./document_extracted.txt
```

## 🔧 技术原理

### 1. 文本提取
- 使用 `pdfminer.six` 解析PDF结构
- 提取纯文本内容
- 保留基本段落格式

### 2. 图片转换
- 使用 `PyMuPDF (fitz)` 渲染PDF页面
- 生成2x分辨率PNG图像
- 保持视觉完整性

### 3. OCR识别
- 使用 `PyMuPDF` 转换为PNG图片
- 使用 `Tesseract OCR` 识别文字
- 支持 `eng` (英文) + `chi_sim` (简体中文)

## 📁 项目结构

```
pdf-extractor/
├── pdf_processor.py    # 主程序入口
├── pdf_text_extractor.py  # 文本提取模块
├── pdf_to_image.py      # 图片转换模块
├── pdf_ocr_processor.py # OCR识别模块
├── SKILL.md            # 技能说明
└── README.md           # 项目说明
```

## ⚙️ 配置选项

### 输出参数

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `max_pages` | 最大处理页数 | 5 |
| `output_file` | 输出文件路径 | 自动生成 |
| `output_dir` | 图片输出目录 | 自动生成 |

## 🐛 常见问题

### 1. OCR识别失败

**问题**: Tesseract未安装或语言包缺失

**解决**:
```bash
# 检查Tesseract版本
tesseract --version

# 安装中文语言包
apt-get install tesseract-ocr-chi-sim
```

### 2. 提取的文字乱码

**问题**: PDF编码问题

**解决**: 使用OCR模式重新识别

### 3. 内存不足

**问题**: 处理大文件时内存溢出

**解决**: 减少处理页数
```bash
python pdf_processor.py auto input.pdf output.txt 5
```

## 📈 性能优化

- **图片分辨率**: 2x缩放（平衡质量和性能）
- **分页处理**: 避免内存溢出
- **批量处理**: 支持批量处理多个PDF

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

MIT License - 详见 [LICENSE](LICENSE) 文件

## 👤 作者

霞光

## 🙏 致谢

- [pdfminer.six](https://github.com/pdfminer/pdfminer.six) - PDF解析库
- [PyMuPDF](https://pymupdf.readthedocs.io/) - PDF渲染库
- [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) - OCR引擎
