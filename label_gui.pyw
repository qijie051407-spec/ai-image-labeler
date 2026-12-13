#!/usr/bin/env python3
"""AI 图片批量标注 - 图形界面版（双击运行，不用敲命令）。

给图片右上角批量添加 AI 标注（如「Создано ИИ」），
大小按图片宽度自动缩放，颜色按背景明暗自动切换黑白。
标注好的图片输出到原图旁边的 labeled 文件夹，原图不动。
"""

import os
import sys
import tkinter as tk
from tkinter import filedialog, messagebox

try:
    from PIL import Image
    from label import label_image, IMAGE_EXTS
except ImportError:
    root = tk.Tk()
    root.withdraw()
    messagebox.showerror(
        "缺少组件",
        "还差一步：请先打开命令提示符，输入下面这行回车，装完再双击我：\n\n"
        "pip install Pillow",
    )
    sys.exit(1)


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("AI 图片批量标注")
        self.geometry("480x340")
        self.minsize(480, 340)
        self.files = []

        tk.Label(self, text="给图片批量添加 AI 标注", font=("", 14, "bold")).pack(pady=(16, 4))
        tk.Label(self, text="标注加在右上角，大小和黑白颜色自动调整，原图不会被修改").pack()

        btn_row = tk.Frame(self)
        btn_row.pack(pady=16)
        tk.Button(btn_row, text="选择图片（可多选）", width=18,
                  command=self.pick_files).pack(side="left", padx=6)
        tk.Button(btn_row, text="选择整个文件夹", width=18,
                  command=self.pick_folder).pack(side="left", padx=6)

        self.info = tk.Label(self, text="还没有选择图片", fg="#555555")
        self.info.pack()

        text_row = tk.Frame(self)
        text_row.pack(pady=14)
        tk.Label(text_row, text="标注文字（填你想要的）：").pack(side="left")
        self.text_var = tk.StringVar(value=self.load_last_text())
        tk.Entry(text_row, textvariable=self.text_var, width=24).pack(side="left")

        tk.Button(self, text="开始标注", width=20, height=2,
                  command=self.run).pack(pady=6)

        self.status = tk.Label(self, text="", fg="#1a7f37")
        self.status.pack(pady=6)

    @staticmethod
    def config_path():
        # 打包成 exe 后，配置文件放在 exe 旁边；脚本运行时放在脚本旁边
        if getattr(sys, "frozen", False):
            base = os.path.dirname(sys.executable)
        else:
            base = os.path.dirname(os.path.abspath(__file__))
        return os.path.join(base, "label_config.txt")

    def load_last_text(self):
        """上次用的标注文字，下次打开自动填好；第一次用默认英语。"""
        try:
            with open(self.config_path(), encoding="utf-8") as f:
                saved = f.read().strip()
            if saved:
                return saved
        except OSError:
            pass
        return "Made with AI"

    def save_last_text(self, text):
        try:
            with open(self.config_path(), "w", encoding="utf-8") as f:
                f.write(text)
        except OSError:
            pass

    def pick_files(self):
        paths = filedialog.askopenfilenames(
            title="选择图片",
            filetypes=[("图片", "*.jpg *.jpeg *.png *.webp *.bmp"), ("所有文件", "*.*")],
        )
        if paths:
            self.files = list(paths)
            self.info.config(text=f"已选择 {len(self.files)} 张图片")
            self.status.config(text="")

    def pick_folder(self):
        folder = filedialog.askdirectory(title="选择装图片的文件夹")
        if folder:
            self.files = [
                os.path.join(folder, name)
                for name in sorted(os.listdir(folder))
                if os.path.splitext(name)[1].lower() in IMAGE_EXTS
            ]
            self.info.config(text=f"文件夹里有 {len(self.files)} 张图片")
            self.status.config(text="")

    def run(self):
        if not self.files:
            messagebox.showwarning("还没选图", "先点上面的按钮选择图片或文件夹。")
            return
        text = self.text_var.get().strip() or "Made with AI"
        self.save_last_text(text)
        done, failed = 0, 0
        out_dir = None
        for path in self.files:
            try:
                out_dir = os.path.join(os.path.dirname(os.path.abspath(path)), "labeled")
                os.makedirs(out_dir, exist_ok=True)
                with Image.open(path) as img:
                    out = label_image(img, text=text)
                name = os.path.splitext(os.path.basename(path))[0] + ".jpg"
                out.save(os.path.join(out_dir, name), quality=92)
                done += 1
            except Exception:
                failed += 1
        msg = f"完成 {done} 张"
        if failed:
            msg += f"，{failed} 张失败"
        if out_dir:
            msg += f"\n标注好的图片在：{out_dir}"
        self.status.config(text=msg)


if __name__ == "__main__":
    App().mainloop()
