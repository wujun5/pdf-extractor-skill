# PDF Extractor Skill

集成三种PDF处理方法的统一Skill，支持文本提取、图片转换和OCR识别。

## 功能特性

✅ **文本提取**: 从文本型PDF中提取可编辑文本
✅ **图片转换**: 将PDF页面转换为高质量PNG图片
✅ **OCR识别**: 对扫描件PDF进行文字识别（支持中英文）
✅ **自动模式**: 智能选择最佳处理方法
✅ **错误处理**: 多种异常捕获，确保稳定运行
✅ **性能优化**: 分页处理，避免内存溢出

## 安装依赖

### Python库
```bash
pip install -r requirements.txt
```

### 系统依赖（OCR需要）
```bash
# Ubuntu/Debian
sudo apt-get install tesseract-ocr
sudo apt-get install tesseract-ocr-chi-sim

# macOS
brew install tesseract

# Windows
# 下载安装包: https://github.com/UB-Mannheim/tesseract/wiki
```

## 使用方法

### 1. 文本提取
```bash
python pdf_processor.py extract <pdf_file> [output_file] [max_pages]
```

**示例**：
```bash
python pdf_processor.py extract report.pdf output.txt 5
```

### 2. 图片转换
```bash
python pdf_processor.py images <pdf_file> [output_dir] [pages_to_convert]
```

**示例**：
```bash
python pdf_processor.py images report.pdf ./images 3
```

### 3. OCR识别
```bash
python pdf_processor.py ocr <pdf_file> [output_file] [pages_to_process]
```

**示例**：
```bash
python pdf_processor.py ocr scan.pdf output.txt 10
```

### 4. 自动模式
```bash
python pdf_processor.py auto <pdf_file> [output_file] [max_pages]
```

**示例**：
```bash
python pdf_processor.py auto report.pdf output.txt 10
```

自动模式会：
1. 先尝试文本提取
2. 失败则自动转为图片+OCR模式

## 技术原理

```
PDF输入
  ├─→ 文本提取 (pdfminer.six)
  │   ├─→ 成功 → 文本结果
  │   └─→ 失败 → 转图片
  │
  ├─→ 图片转换 (PyMuPDF)
  │
  └─→ OCR识别 (Tesseract OCR)
      └─→ 文字提取
```

## 输出示例

### 文本提取输出
```
📄 PDF总页数: 10
📚 处理页数: 5
📖 文本提取成功! 提取字符数: 12345
💾 结果保存到: output.txt
⏱️  总耗时: 1.23 秒
```

### OCR识别输出
```
📄 PDF总页数: 5
🔧 Tesseract版本: 5.3.0
🔄 OCR处理第 1/5 页...
   ✅ 提取 500 个字符
...
✅ OCR处理完成! 总字符数: 2000
💾 结果保存到: output.txt
⏱️  总耗时: 5.67 秒
```

### 自动模式输出
```
🚀 自动模式处理 PDF: report.pdf
📊 预处理前 10 页...
📄 PDF总页数: 10
📖 第一步：尝试文本提取...
✅ 文本提取成功! 提取字符数: 5000
💾 结果保存到: output.txt
⏱️  总耗时: 2.34 秒
```

## 处理流程

### 自动模式流程
```
1. 检查依赖
   ├─ pdfminer.six → 文本提取
   ├─ PyMuPDF → 图片转换
   └─ Tesseract OCR → OCR识别

2. 尝试文本提取
   ├─ 成功 → 输出文本结果
   └─ 失败 → 进入图片+OCR流程

3. 图片+OCR流程
   ├─ PyMuPDF转PNG (2x分辨率)
   ├─ Tesseract OCR识别
   └─ 保存识别结果
```

## 性能指标

| 操作 | 处理速度 | 内存占用 |
|------|----------|----------|
| 文本提取 | 1-5页/秒 | ~50MB |
| 图片转换 | 10-20页/秒 | ~100MB |
| OCR识别 | 2-5页/秒 | ~150MB |

## 支持的文件格式

- ✅ PDF (输入)
- ✅ PNG (输出图片)
- ✅ TXT (输出文本)
- ✅ UTF-8编码 (输出文本)

## 注意事项

1. **PDF类型**:
   - 文本型PDF: 使用 `extract` 或 `auto` 模式
   - 扫描件PDF: 使用 `ocr` 或 `auto` 模式

2. **语言支持**:
   - 默认支持: 英文 + 简体中文
   - 其他语言: 需要安装对应Tesseract语言包

3. **权限问题**:
   - 确保有PDF文件的读取权限
   - 输出目录需要有写入权限

4. **OCR准确率**:
   - 扫描质量越高，识别准确率越高
   - 建议使用300 DPI以上的扫描件

## 故障排除

### 文本提取返回空内容
- 可能是扫描件PDF，尝试使用 `ocr` 或 `auto` 模式

### Tesseract未安装
```bash
# Ubuntu/Debian
sudo apt-get install tesseract-ocr
sudo apt-get install tesseract-ocr-chi-sim

# macOS
brew install tesseract
```

### PyMuPDF未安装
```bash
pip install PyMuPDF
```

## 许可证

MIT License

## 作者

霞光

## 版本

v1.0.0
