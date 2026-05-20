#数据集提取脚本
# 说明：请先使用RAR等工具解压数据集，然后运行此脚本即可将所有MP4和TXT文件提取到指定的输出文件夹中。
import os
import shutil

# =========================
# 修改成你的总文件夹路径
# =========================
ROOT_DIR = r"H:\数据集"

# 输出文件夹
MP4_DIR = os.path.join(ROOT_DIR, "MP4file")
TXT_DIR = os.path.join(ROOT_DIR, "txtFile")

# 创建输出文件夹
os.makedirs(MP4_DIR, exist_ok=True)
os.makedirs(TXT_DIR, exist_ok=True)


def safe_copy(src_path, dst_dir):
    """
    防止文件重名覆盖
    """

    filename = os.path.basename(src_path)
    dst_path = os.path.join(dst_dir, filename)

    # 若文件重名
    if os.path.exists(dst_path):

        name, ext = os.path.splitext(filename)

        count = 1

        while True:

            new_name = f"{name}_{count}{ext}"
            new_path = os.path.join(dst_dir, new_name)

            if not os.path.exists(new_path):
                dst_path = new_path
                break

            count += 1

    shutil.copy2(src_path, dst_path)

    print(f"复制成功: {dst_path}")


# =========================
# 遍历所有文件
# =========================
for root, dirs, files in os.walk(ROOT_DIR):

    # 跳过输出文件夹自身
    if root.startswith(MP4_DIR) or root.startswith(TXT_DIR):
        continue

    for file in files:

        file_path = os.path.join(root, file)

        # 提取 MP4
        if file.lower().endswith(".mp4"):
            safe_copy(file_path, MP4_DIR)

        # 提取 TXT
        elif file.lower().endswith(".txt"):
            safe_copy(file_path, TXT_DIR)

print("\n全部提取完成！")