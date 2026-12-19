# -*- coding: utf-8 -*-
"""
老式 .ppt 批量转 .pptx + 逐页导出 PNG。

依赖：pip install pywin32
环境：Windows + 已安装 WPS Office（Kwpp.Application COM）

用法：
    python convert_ppt.py <源目录> <pptx输出目录> <图片输出目录>

源目录下递归查找 .ppt 文件，逐个转成 .pptx 并导出每页 PNG。
每个文件独立启动 WPS 进程（隔离崩溃）。
"""
import sys, os, glob
import win32com.client

def convert_one(src, pptx_path, img_dir):
    os.makedirs(os.path.dirname(pptx_path), exist_ok=True)
    os.makedirs(img_dir, exist_ok=True)
    app = win32com.client.Dispatch("Kwpp.Application")
    try:
        # 位置参数：ReadOnly=True, Untitled=False, WithWindow=False
        pres = app.Presentations.Open(src, True, False, False)
        pres.SaveAs(pptx_path, 24)  # 24 = ppSaveAsOpenXMLPresentation
        pres.Export(img_dir, "PNG", 1280, 960)  # 逐页导出
        pres.Close()
        return True
    except Exception as e:
        print("FAIL", os.path.basename(src), repr(e)[:150])
        return False
    finally:
        try:
            app.Quit()
        except Exception:
            pass

def main():
    src_dir = sys.argv[1]
    pptx_dir = sys.argv[2]
    img_root = sys.argv[3]
    files = glob.glob(os.path.join(src_dir, '**', '*.ppt'), recursive=True)
    for f in files:
        tag = os.path.splitext(os.path.basename(f))[0]
        pptx_path = os.path.join(pptx_dir, tag + '.pptx')
        img_dir = os.path.join(img_root, tag)
        ok = convert_one(f, pptx_path, img_dir)
        print(("OK  " if ok else "FAIL"), tag)

if __name__ == '__main__':
    main()
