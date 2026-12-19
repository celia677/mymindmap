# -*- coding: utf-8 -*-
"""
英文对齐断行脚本：把 markmap 源 md 里「中文行 + 英文行」对中，
过长的英文均衡拆成两行，每行宽度尽量对齐中文行。

视觉宽度估算：中文/全角=2，英文/数字/空格=1。
规则：英文视觉宽度 > 中文宽度 * 1.3 才拆；否则保持一行。
断行在词边界（空格）处，不劈开单词；两行尽量均衡。

用法：
    python wrap_en.py <输入.md> [输出.md]
默认原地处理（覆盖输入）。
"""
import sys

def vwidth(s):
    """估算视觉宽度：全角字符=2，半角字符=1"""
    return sum(2 if ord(c) > 127 else 1 for c in s)

def wrap_balanced(en, target_w):
    """把英文按 target_w 均衡拆成两行（词边界断行）。返回 [line1, line2] 或 [en]"""
    words = en.split(' ')
    if len(words) < 2:
        return [en]
    total_w = vwidth(en)
    # 找最接近 target_w 的断点
    best_k = None
    best_diff = float('inf')
    w1 = 0
    for k in range(1, len(words)):
        w1 += vwidth(words[k-1]) + (1 if k > 1 else 0)
        diff = abs(w1 - target_w)
        if diff < best_diff:
            best_diff = diff
            best_k = k
    if best_k is None or best_k >= len(words):
        return [en]
    line1 = ' '.join(words[:best_k])
    line2 = ' '.join(words[best_k:])
    return [line1, line2]

def process(text):
    lines = text.split('\n')
    out = []
    i = 0
    n = len(lines)
    while i < n:
        l = lines[i]
        # 判断「中文行 + 英文行」对：中文行以 '- ' 或 '#' 开头，行尾恰好两个空格（硬换行标记）
        is_zh = (l.startswith('- ') or l.startswith('#')) and l.endswith('  ')
        if is_zh and i + 1 < n:
            zh = l[:-2]  # 去掉尾部两空格
            en = lines[i+1].rstrip()
            # 英文行应为纯英文（非白话子节点、非空、非缩进）
            if en and not en.startswith('  - 白话') and not en.startswith('  '):
                zw = vwidth(zh)
                ew = vwidth(en)
                if ew > zw * 1.3:
                    parts = wrap_balanced(en, zw)
                    out.append(l)  # 中文行原样
                    # 英文拆成多行，用「两空格+换行」连接
                    for pi, p in enumerate(parts):
                        if pi < len(parts) - 1:
                            out.append(p + '  ')  # 中间行末尾两空格=继续换行
                        else:
                            out.append(p)  # 最后一行
                    i += 2
                    continue
        out.append(l)
        i += 1
    return '\n'.join(out)

def main():
    src = sys.argv[1] if len(sys.argv) > 1 else '营销管理思维导图.md'
    dst = sys.argv[2] if len(sys.argv) > 2 else src
    text = open(src, encoding='utf-8').read()
    result = process(text)
    open(dst, 'w', encoding='utf-8').write(result)
    # 统计处理了多少处
    print('英文断行处理完成:', dst)

if __name__ == '__main__':
    main()
