# 老式 .ppt 转 .pptx + 逐页导出图片

老式 `.ppt` 是 OLE 二进制格式（文件头 `d0cf 11e0`），`markitdown` 只支持 `.pptx`，无法直接读。需先用 WPS 的 COM 接口转 `.pptx`，并逐页导出 PNG 用于截取图表。

## 前提
- Windows + 已安装 WPS Office（`Kwpp.Application` COM 可用）
- `pip install pywin32 markitdown "markitdown[pptx]"`

## 转换脚本（关键点）
- 用 `win32com.client.Dispatch("Kwpp.Application")` 获取 WPS 应用
- **不要**设 `app.Visible = False`（WPS Kwpp 不支持，会报错）
- 每个文件**独立进程**处理（WPS 崩溃会污染后续文件，隔离更稳）
- `Open` 调用用位置参数，避免关键字参数导致动态 dispatch 失败
- 转 `.pptx`：`pres.SaveAs(pptx_path, 24)`（24 = ppSaveAsOpenXMLPresentation）
- 导出图片：`pres.Export(图片目录, "PNG", 每页宽, 每页高)`（Export 会导出**全部页**为 slide_01.png ~ slide_NN.png）

## 参考实现（完整脚本见 `scripts/convert_ppt.py`）

```python
import win32com.client, os

def convert_one(src, pptx_path, img_dir):
    app = win32com.client.Dispatch("Kwpp.Application")
    try:
        pres = app.Presentations.Open(src, True, False, False)  # ReadOnly, Untitled, WithWindow
        pres.SaveAs(pptx_path, 24)
        pres.Export(img_dir, "PNG", 1280, 960)  # 逐页导出图片
        pres.Close()
    finally:
        app.Quit()
```

## 图片命名规则
导出后图片按页命名 `slide_01.png` ~ `slide_NN.png`，与 markitdown 提取文本里的 `<!-- Slide number: X -->` 注释对应，可据此把「知识点 → 所在页 → 图片」对齐，截取关键图表。

## 提取文本
转换得到 `.pptx` 后：
```bash
python -m markitdown 输出.pptx > 输出.md
```

## 图表筛选
- 教材原图常以 `fig` 开头（`fig01.jpg` 等），照片以 `ph`/`j0` 开头。
- 只截取**模型图/框架图/流程图/数据图**（教学价值高），跳过装饰性照片、纯案例图。
