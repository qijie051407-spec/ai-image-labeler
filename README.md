# ai-image-labeler

## 📥 下载 Download（Windows 绿色版，不用安装）

**[👉 点这里下载 ai-image-labeler-windows.zip](https://github.com/qijie051407-spec/ai-image-labeler/releases/latest/download/ai-image-labeler-windows.zip)**

解压后双击里面的 **ai-image-labeler.exe**（蓝色图标）就能用，什么都不用装。
中文说明在本页下方「中文说明」一节。所有版本在
[Releases 页面](https://github.com/qijie051407-spec/ai-image-labeler/releases)。

Batch-add an AI-disclosure label (e.g. "Создано ИИ", "Made with AI") to your
images — sized automatically to the image width, with black/white text chosen
by the background brightness so it stays readable on any picture.

Built for social-media creators who post AI-generated images and need a
visible disclosure on every post.

![Before and after: AI label added to the top-right corner](demo.png)

## Features

- Labels a single image, many images, or a whole folder in one run
- Label width scales with the image (default: 16% of image width)
- Text color auto-switches black/white based on the background, with outline
- Custom label text in any language (Cyrillic, Latin, …)
- GUI version for non-programmers: double-click and pick your images
- No uploads, no accounts — runs fully offline

## Usage

**Windows, no setup:** download `ai-image-labeler-windows.zip` from the
[Releases](../../releases) page, unzip it, and double-click
`ai-image-labeler.exe`. Portable, nothing to install.
Pick images or a folder, type whatever label text you want (default:
"Made with AI"; the app remembers your text for next time), click 开始标注
(Start). Labeled images appear in a `labeled/` folder next to the originals.

**From source** (any OS): requires Python 3 and Pillow (`pip install Pillow`).
Double-click `label_gui.pyw` for the GUI, or use the command line below.

**Command line:**

```bash
# One image, default label "Made with AI"
python3 label.py photo.jpg

# A whole folder, Russian label
python3 label.py ./images/ -t "Создано ИИ"

# Custom output folder and label size (20% of image width)
python3 label.py a.jpg b.png -o ./out --width 0.20
```

Originals are never modified.

---

## 中文说明（给朋友们的版本）

这是一个免费小工具：给 AI 生成的图片**批量加上标注**，比如右上角的
"Made with AI"，也可以改成俄语「Создано ИИ」或你自己的署名。
发帖子之前把图过一遍，一张张手动加标注的麻烦就省了。

- 标注大小按图片宽度自动缩放，大图小图都合适
- 背景深自动用白字，背景浅自动用黑字，带描边，怎么都看得清
- 标注文字可以改，俄语、英语、中文都行
- 原图不会被修改，标注好的图单独放在一个文件夹里
- 完全离线运行，不上传你的图片，不要账号

### 怎么用（Windows，不用懂编程）

**最简单：下载绿色版，什么都不用装**

到 [Releases 页面](../../releases) 下载 **ai-image-labeler-windows.zip**，
解压后双击里面的 **ai-image-labeler.exe**（蓝色图标）：
点「选择图片」或「选择整个文件夹」→ 点「开始标注」。
标注好的图片就在原图旁边的 **labeled** 文件夹里。
压缩包里还有一份「使用说明.txt」。

标注文字填你自己想要的：默认是英语 "Made with AI"，
想用俄语就改成「Создано ИИ」，想用中文、署自己的名字都行。
改完它会记住，下次打开自动填好，不用重复改。

（第一次打开如果 Windows 弹出蓝色提示，点「更多信息」→「仍要运行」。
这是因为软件没买数字签名，不是病毒，源码都在这个页面上可以检查。）

---

下面是备用方法（下载不到 exe 时才需要）：

**第一步：装 Python（只装一次）**
到 https://www.python.org/downloads/ 下载安装。安装时记得勾选
**Add Python to PATH** 这个选项，再点 Install Now。

**第二步：装一个组件（只装一次）**
按 Win+R，输入 `cmd` 回车，在黑窗口里输入下面这行回车：

```
pip install Pillow
```

**第三步：下载这个工具**
在本页右上方点绿色的 **Code** 按钮 → **Download ZIP**，
下载后解压到一个文件夹。

**第四步：双击运行**
双击文件夹里的 **label_gui.pyw**，会弹出一个小窗口：
点「选择图片」或「选择整个文件夹」→ 点「开始标注」。
标注好的图片就在原图旁边的 **labeled** 文件夹里。

### 命令行用法（懂一点电脑的）

```bash
python3 label.py 图片.jpg                    # 单张，默认 "Made with AI"
python3 label.py ./图片文件夹/ -t "Создано ИИ"  # 整文件夹，自定义文字
python3 label.py a.jpg b.png -o ./out --width 0.20
```

## Code signing policy

Free code signing provided by SignPath.io, certificate by SignPath Foundation.

- Author, reviewer and approver: [qijie051407-spec](https://github.com/qijie051407-spec)
- Only binaries built by GitHub Actions from this repository's tagged
  releases are submitted for signing. Locally built binaries are never signed.
- This program does not collect or transmit any user data. It runs fully
  offline and does not upload images anywhere.

## License

MIT
