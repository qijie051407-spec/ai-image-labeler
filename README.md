# ai-image-labeler

Batch-add an AI-disclosure label (e.g. "Создано ИИ", "Made with AI") to your
images — sized automatically to the image width, with black/white text chosen
by the background brightness so it stays readable on any picture.

Built for social-media creators who post AI-generated images and need a
visible disclosure on every post.

## Features

- Labels a single image, many images, or a whole folder in one run
- Label width scales with the image (default: 16% of image width)
- Text color auto-switches black/white based on the background, with outline
- Custom label text in any language (Cyrillic, Latin, …)
- No uploads, no accounts — runs fully offline

## Usage

Requires Python 3 and Pillow (`pip install Pillow`).

```bash
# One image, default Russian label «Создано ИИ»
python3 label.py photo.jpg

# A whole folder, English label
python3 label.py ./images/ -t "Made with AI"

# Custom output folder and label size (20% of image width)
python3 label.py a.jpg b.png -o ./out --width 0.20
```

Labeled images are written to the output folder (`labeled/` by default);
originals are never modified.

## 中文说明

给图片批量添加 AI 标注（如右上角的「Создано ИИ」）：标注大小按图片宽度
自动缩放，文字颜色按背景明暗自动切换黑白并带描边，深色图、浅色图都看得清。

```bash
python3 label.py 图片.jpg              # 单张，默认俄语标注
python3 label.py ./图片文件夹/ -t "AI 生成"   # 整文件夹，自定义文字
```

原图不会被修改，标注好的图片输出到 `labeled/` 文件夹。

## License

MIT
