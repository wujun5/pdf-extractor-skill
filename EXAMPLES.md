# PDF Extractor Skill - 使用示例

## 快速开始

### 1. 安装依赖

```bash
# 安装Python依赖
pip install -r requirements.txt

# 安装系统依赖（OCR需要）
# Ubuntu/Debian
sudo apt-get install tesseract-ocr
sudo apt-get install tesseract-ocr-chi-sim

# macOS
brew install tesseract
```

### 2. 准备PDF文件

将你的PDF文件放在当前目录或指定路径。

### 3. 运行示例

#### 示例1: 文本提取（文本型PDF）

```bash
python3 pdf_processor.py extract example.txt.pdf output.txt 5
```

**预期输出**:
```
📝 命令: 文本提取
📄 PDF: example.txt.pdf
📤 输出: output.txt
📚 处理页数: 5
📄 PDF总页数: 10
📖 文本提取成功! 提取字符数: 5000
💾 结果保存到: output.txt
⏱️  总耗时: 1.23 秒
```

#### 示例2: 图片转换

```bash
python3 pdf_processor.py images example.pdf ./images 3
```

**预期输出**:
```
🖼️  命令: 图片转换
📄 PDF: example.pdf
📁 输出目录: ./images
📚 转换页数: 3
📄 PDF总页数: 10
🖼️  转换第 1/3 页...
   ✅ 保存: ./images/page_001.png (2400x3200)
...
✅ 图片转换完成! 共 3 张图片
⏱️  总耗时: 0.45 秒
```

#### 示例3: OCR识别（扫描件PDF）

```bash
python3 pdf_processor.py ocr scan.pdf output.txt 10
```

**预期输出**:
```
🔄 命令: OCR识别
📄 PDF: scan.pdf
📤 输出: output.txt
📚 处理页数: 10
📄 PDF总页数: 10
🔧 Tesseract版本: 5.3.0
🔄 OCR处理第 1/10 页...
   ✅ 提取 500 个字符
...
✅ OCR处理完成! 总字符数: 5000
💾 结果保存到: output.txt
⏱️  总耗时: 5.67 秒
```

#### 示例4: 自动模式（推荐）

```bash
python3 pdf_processor.py auto example.pdf output.txt 10
```

**预期输出**:
```
🚀 命令: 自动模式
📄 PDF: example.pdf
📤 输出: output.txt
📚 处理页数: 10
🚀 自动模式处理 PDF: example.pdf
📊 预处理前 10 页...
📄 PDF总页数: 10
📖 第一步：尝试文本提取...
✅ 文本提取成功! 提取字符数: 5000
💾 结果保存到: output.txt
⏱️  总耗时: 2.34 秒
```

## 实际案例

### 案例1: 处理论文PDF

```bash
# 文本型论文
python3 pdf_processor.py auto paper.pdf paper_extracted.txt 50

# 扫描版论文
python3 pdf_processor.py ocr paper_scan.pdf paper_ocr.txt 50
```

### 案例2: 提取合同内容

```bash
# 从合同中提取关键信息
python3 pdf_processor.py extract contract.pdf contract_content.txt 10
```

### 案例3: 转换为图片用于标记

```bash
# 将PDF转为图片便于标记
python3 pdf_processor.py images document.pdf ./marked_images 20
```

## 常见问题

### Q1: 文本提取返回空内容怎么办？

**A**: 说明PDF可能是扫描件，请使用 `ocr` 或 `auto` 模式。

```bash
python3 pdf_processor.py ocr document.pdf output.txt 10
```

### Q2: OCR识别准确率不高？

**A**:
- 确保使用高质量扫描件（300 DPI以上）
- 安装完整的中文字体
- 尝试多次识别

```bash
# 安装中文字体
sudo apt-get install fonts-wqy-microhei
```

### Q3: 处理大文件时内存不足？

**A**: 使用分页处理模式，减少每次处理的页数。

```bash
# 分批处理，每次10页
python3 pdf_processor.py auto large.pdf output.txt 10
```

## 输出文件说明

### 文本提取输出
- 格式: UTF-8编码的文本文件
- 内容: PDF中的所有可提取文本
- 适用: 文本型PDF、扫描质量较高的PDF

### 图片输出
- 格式: PNG格式
- 分辨率: 2x缩放（高质量）
- 数量: 根据指定的页数

### OCR输出
- 格式: UTF-8编码的文本文件
- 内容: 识别的文字，保留页面结构
- 适用: 扫描件PDF、图片型PDF

## 技术参数

### 推荐参数

| PDF类型 | 命令 | 处理页数 | 输出格式 |
|---------|------|----------|----------|
| 文本型 | `auto` | 10-20 | TXT |
| 扫描件 | `ocr` | 5-10 | TXT |
| 高清图片 | `images` | 3-5 | PNG |

### 性能优化

- **小文件（<10页）**: 直接处理全部
- **中文件（10-50页）**: 分批处理，每批10页
- **大文件（>50页）**: 分多天处理，或使用服务器

## 集成到其他系统

### 作为Python库使用

```python
from pdf_processor import auto_extract

# 自动处理PDF
result = auto_extract(
    pdf_path="document.pdf",
    output_path="output.txt",
    max_pages=10
)

if result:
    print("处理成功!")
else:
    print("处理失败!")
```

### 通过命令行调用

```bash
# Shell脚本调用
python3 pdf_processor.py auto input.pdf output.txt $N
```

## 下一步

- 查看 [SKILL.md](SKILL.md) 了解详细功能
- 查看 [README.md](README.md) 了解技术细节
- 在GitHub上查看 [Issues](https://github.com/wujun5/pdf-extractor-skill/issues)
