# PDF Extractor Skill

集成三种PDF处理方法的统一Skill，支持文本提取、图片转换和OCR识别。

## 功能

- **文本提取**: 从文本型PDF中提取可编辑文本
- **图片转换**: 将PDF页面转换为高质量PNG图片
- **OCR识别**: 对扫描件PDF进行文字识别（支持中英文）

## 使用方法

### 1. 文本提取（适用于文本型PDF）

```bash
python pdf_processor.py extract <pdf_file_path> [output_file] [max_pages]
```

**示例**：
```bash
python pdf_processor.py extract input.pdf output.txt 5
```

### 2. 转换为图片

```bash
python pdf_processor.py images <pdf_file_path> [output_dir] [pages_to_convert]
```

**示例**：
```bash
python pdf_processor.py images input.pdf ./output_images 5
```

### 3. OCR识别（适用于扫描件PDF）

```bash
python pdf_processor.py ocr <pdf_file_path> [output_file] [pages_to_process]
```

**示例**：
```bash
python pdf_processor.py ocr input.pdf output.txt 5
```

### 4. 自动模式（智能选择处理方法）

```bash
python pdf_processor.py auto <pdf_file_path> [output_file] [max_pages]
```

**示例**：
```bash
python pdf_processor.py auto input.pdf output.txt 10
```

自动模式会：
1. 首先尝试文本提取
2. 如果失败或返回空内容，自动转为图片+OCR模式

## 输出格式

- **文本输出**: UTF-8编码的.txt文件
- **图片输出**: PNG格式，2x分辨率
- **OCR输出**: UTF-8编码的.txt文件，包含完整OCR识别结果

## 依赖要求

### Python库
```
pdfminer.six>=20221102
PyMuPDF>=1.23.0
Pillow>=10.0.0
pytesseract>=0.3.10
```

### 系统依赖（OCR需要）
- **Tesseract OCR引擎**: 下载地址 https://github.com/UB-Mannheim/tesseract/wiki
- **语言包**:
  - `eng`: 英文
  - `chi_sim`: 简体中文
  - `chi_tra`: 繁体中文

## 技术原理

### 1. 文本提取
使用 `pdfminer.six` 解析PDF结构，提取纯文本内容。

### 2. 图片转换
使用 `PyMuPDF (fitz)` 将PDF页面渲染为高分辨率PNG图像。

### 3. OCR识别
使用 `PyMuPDF` 转换为图片 + `Tesseract OCR` 识别文字，支持中英文混合识别。

## 处理流程

```
PDF输入
  ├─→ [自动模式]
  │   ├─→ 文本提取尝试
  │   │   ├─→ 成功 → 返回文本结果
  │   │   └─→ 失败 → 图片+OCR
  │
  ├─→ [强制文本模式]
  │   └─→ pdfminer.six提取文本
  │
  ├─→ [强制图片模式]
  │   └─→ PyMuPDF转PNG
  │
  └─→ [强制OCR模式]
      ├─→ PyMuPDF转PNG
      └─→ Tesseract OCR识别
```

## 性能优化

- **图片分辨率**: 2x缩放（平衡质量和性能）
- **分页处理**: 支持分页处理，避免内存溢出
- **错误处理**: 多种异常捕获，确保程序稳定运行

## 输出统计

程序会输出处理统计信息：
- PDF总页数
- 处理页数
- 提取字符数
- 处理耗时

## 许可证

MIT License

## 作者

霞光

## 版本

1.0.0
