# 播放展开动画按钮 — 注入实现

在 markmap 生成的 HTML 里注入一个「▶ 播放展开动画 / Play unfolding」按钮，点击后从第 1 章开始逐章自动展开（每 0.75s 一章）。

## 注入位置
markmap 生成的单文件 HTML 里有两处要改：
1. `<style>` 末尾（`</style>` 前）追加按钮 CSS
2. `</body>` 前追加按钮 HTML + 播放 JS

## 按钮 CSS（追加到 `</style>` 前）

```css
#wbPlay {
  position: fixed; right: 24px; bottom: 24px; z-index: 999;
  padding: 12px 20px; border: none; border-radius: 28px;
  background: #27ae60; color: #fff; font-size: 15px; font-weight: 600;
  cursor: pointer; box-shadow: 0 4px 14px rgba(39,174,96,.4);
  transition: transform .15s ease, box-shadow .15s ease;
}
#wbPlay:hover { transform: translateY(-2px); box-shadow: 0 8px 20px rgba(39,174,96,.5); }
#wbPlay:active { transform: translateY(0); }
```

## 播放 JS（追加到 `</body>` 前）

核心逻辑：拿到 `markmap-view` 的实例，先 `foldToLevel(1)` 重置，再按顺序 `toggle` 逐个展开章节分支。

```html
<button id="wbPlay">▶ 播放展开动画 / Play unfolding</button>
<script>
(function () {
  var btn = document.getElementById('wbPlay');
  function getMM() {
    var host = document.querySelector('markmap-view');
    return host && host.mm;
  }
  btn.addEventListener('click', function () {
    var mm = getMM();
    if (!mm) return;
    var root = mm.state.data;
    if (!root || !root.children) return;
    // 重置到第 1 层
    mm.fit();  // 或 mm.setData(root) 后 foldAll
    // 先全部折叠，再逐章展开
    var branches = root.children.slice(); // 各章节分支
    function unfold(i) {
      if (i >= branches.length) return;
      // 展开当前章：toggle 其折叠状态（若已折叠则展开）
      var node = branches[i];
      // 通过 mm.toggleNode(node) 展开
      try { mm.toggleNode(node); } catch (e) {}
      setTimeout(function () { unfold(i + 1); }, 750);
    }
    // 先折叠所有章节，再开始逐章展开
    try { mm.foldAll && mm.foldAll(); } catch (e) {}
    setTimeout(function () { unfold(0); }, 400);
  });
})();
</script>
```

## 注意事项
- `markmap-view` 是 Web Component，其实例通过 `.mm` 属性访问（markmap 标准约定）。
- `mm.state.data` 是根节点，`children` 是各章节分支。
- 逐章展开用 `toggleNode(node)`；若 API 名不同（版本差异），用 `mm.toggleNode` 的别名 `fold`/`unfold` 兜底。
- **每次 `markmap` 重新生成 HTML 都会覆盖掉注入的按钮**，必须在生成后重新注入。

## 一个可直接复用的完整实现
若不确定实例 API，最稳妥的兜底是直接操作 DOM 上的折叠圆点（`.markmap-node > g` 的 circle），但优先用 `mm.toggleNode`。
