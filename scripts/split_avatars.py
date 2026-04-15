"""
WBTI 人格头像切割脚本（v2 — numpy 加速版）
将 6×6 网格大图切割为 36 张独立头像，移除文字标签和多余背景。

用法:
    python split_avatars.py <输入图片路径>

输出目录: ../public/avatars/
依赖: pip install Pillow numpy
"""

import sys
from pathlib import Path
import numpy as np
from PIL import Image

# 6 行 × 6 列，共 36 个人格（含 YI-01 新人王 和 HAHA 傻乐者）
ROWS = 6
COLS = 6

# 按行列顺序排列的人格 code（与生成提示词一致）
CODES = [
    # Row 1
    "996K", "FISH", "PPT!", "TOOL", "COPY", "RUN!",
    # Row 2
    "CEO-s", "CAFE", "MUTE", "FLEX", "QUIT", "FIRE",
    # Row 3
    "SALT", "MEET", "BUG!", "LINK", "5-PM", "HAWK",
    # Row 4
    "WIFI", "RICH", "SLAV", "CHAT", "YELP", "PRO!",
    # Row 5
    "AI-er", "PUA'd", "OKR!", "404", "DDOS", "PING",
    # Row 6
    "MOSS", "LOOT", "DAKA", "BAND", "YI-01", "HAHA",
]

# 输出尺寸（正方形，适合网页使用）
TARGET_SIZE = 512


def safe_name(code: str) -> str:
    """code → 安全文件名"""
    return code.replace("!", "").replace("'", "").replace("-", "_").lower()


def crop_character_zone(arr: np.ndarray, cell_h: int) -> np.ndarray:
    """
    只保留单元格的上部角色区域，裁掉底部文字区域。
    提示词要求：角色在上部 70%，文字在下部 30%。
    实际裁剪取上部 72% 留一点容差，确保不切到角色脚部。
    """
    h = arr.shape[0]
    cut_line = int(h * 0.72)
    return arr[:cut_line, :].copy()


def make_bg_transparent_np(arr: np.ndarray, threshold: int = 235) -> np.ndarray:
    """将接近白色/浅色的背景像素变为透明（numpy 向量化）"""
    rgb = arr[:, :, :3]
    # 所有通道都超过阈值 → 视为白色背景
    white_mask = np.all(rgb > threshold, axis=2)
    arr[white_mask, 3] = 0
    return arr


def trim_transparent_np(arr: np.ndarray, padding: int = 6) -> np.ndarray:
    """裁剪透明边距，只保留有内容的区域"""
    alpha = arr[:, :, 3]
    rows = np.any(alpha > 30, axis=1)
    cols = np.any(alpha > 30, axis=0)

    if not rows.any() or not cols.any():
        return arr

    rmin, rmax = np.where(rows)[0][[0, -1]]
    cmin, cmax = np.where(cols)[0][[0, -1]]

    h, w = arr.shape[:2]
    rmin = max(0, rmin - padding)
    rmax = min(h, rmax + padding + 1)
    cmin = max(0, cmin - padding)
    cmax = min(w, cmax + padding + 1)

    return arr[rmin:rmax, cmin:cmax]


def process(input_path: str):
    src = Path(input_path)
    if not src.exists():
        print(f"错误: 找不到文件 {src}")
        sys.exit(1)

    out_dir = Path(__file__).resolve().parent.parent / "public" / "avatars"
    out_dir.mkdir(parents=True, exist_ok=True)

    img = Image.open(src)
    w, h = img.size
    cell_w = w // COLS
    cell_h = h // ROWS

    print(f"图片尺寸: {w}×{h}")
    print(f"单元格尺寸: {cell_w}×{cell_h}")
    print(f"输出尺寸: {TARGET_SIZE}×{TARGET_SIZE}")
    print(f"输出目录: {out_dir}")
    print(f"开始切割 {len(CODES)} 个人格头像...\n")

    # 转为 RGBA numpy 数组（一次性转换，避免重复 IO）
    img_rgba = img.convert("RGBA")
    full_arr = np.array(img_rgba)

    for idx, code in enumerate(CODES):
        row = idx // COLS
        col = idx % COLS

        y1 = row * cell_h
        y2 = y1 + cell_h
        x1 = col * cell_w
        x2 = x1 + cell_w

        # 切出单元格（拷贝，避免修改原图）
        cell_arr = full_arr[y1:y2, x1:x2].copy()

        # 1. 裁剪掉底部文字区域，只保留上部角色
        cell_arr = crop_character_zone(cell_arr, cell_h)

        # 2. 白色/浅色背景变透明
        cell_arr = make_bg_transparent_np(cell_arr, threshold=235)

        # 3. 裁剪多余透明边距
        cell_arr = trim_transparent_np(cell_arr, padding=8)

        # 4. 转回 PIL，缩放到正方形画布，保持比例居中
        cell_img = Image.fromarray(cell_arr, "RGBA")
        cw, ch = cell_img.size

        if cw == 0 or ch == 0:
            print(f"  ⚠️ {code:>6s} → 空内容，跳过")
            continue

        scale = min(TARGET_SIZE / cw, TARGET_SIZE / ch) * 0.90
        new_w = max(1, int(cw * scale))
        new_h = max(1, int(ch * scale))
        cell_img = cell_img.resize((new_w, new_h), Image.LANCZOS)

        # 放到正方形透明画布上居中
        canvas = Image.new("RGBA", (TARGET_SIZE, TARGET_SIZE), (0, 0, 0, 0))
        offset_x = (TARGET_SIZE - new_w) // 2
        offset_y = (TARGET_SIZE - new_h) // 2
        canvas.paste(cell_img, (offset_x, offset_y), cell_img)

        # 5. 保存为 WebP（高质量 + 透明支持）
        fname = safe_name(code)
        out_path = out_dir / f"{fname}.webp"
        canvas.save(out_path, "WEBP", quality=90, method=6)

        size_kb = out_path.stat().st_size / 1024
        print(f"  ✅ {code:>6s} → {fname}.webp ({size_kb:.1f} KB)")

    print(f"\n🎉 完成！共切割 {len(CODES)} 张头像到 {out_dir}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python split_avatars.py <图片路径>")
        print("示例: python split_avatars.py wbti_avatars.png")
        sys.exit(1)

    process(sys.argv[1])
