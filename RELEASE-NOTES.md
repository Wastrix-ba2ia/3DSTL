# 3DSTL v0.1.6 · 2026-12-19

## 更新内容
- 优化三角形 OBJ 的读取：分批解析和导出，减少大型模型首次生成预览的耗时与内存开销；保留完整几何输入，沿用现有缩略图简化机制。
- 修复部分接近 500 万面的 OBJ 转换超时：本机狐狸模型由超过 150 秒未完成降至约 15 秒，女性人体模型约 21 秒完成。实际速度取决于文件和电脑配置。
- 保留负索引、纹理/法线索引兼容；多边形 OBJ 继续使用原解析器，非法顶点索引会明确拒绝。
- 已验证桌面五个大型 OBJ 的 Windows 缩略图生成。新文件由资源管理器按需请求，首次生成仍需等待，无新增常驻扫描进程。

## 安装与更新
下载 Windows x64 ZIP，解压后运行“安装-Install.exe”。已有桌面版可点击“检查更新”，校验完成后点击“安装更新”。升级会重新绑定已启用的缩略图格式；若仍显示旧图标，可打开管理器修复。

微软商店版 0.2.6.0 单独提交审核，通过后由 Microsoft Store 更新；不使用 GitHub 包替换商店安装文件。

## English
- Stream triangular OBJ files in bounded batches, reducing conversion time and memory use while preserving complete geometry input for the existing thumbnail simplifier.
- Fix conversion timeouts for some models near five million faces: one local fox model improved from a 150-second timeout to about 15 seconds; a human figure completed in about 21 seconds. Performance varies by model and hardware.
- Preserve relative and texture/normal index support; polygons retain the general parser, and invalid vertex indices are rejected.
- Verified Windows thumbnails for five large OBJ files. Explorer generates previews on demand; first generation takes time and no resident scanner is added.
- Desktop upgrades rebind enabled thumbnail formats. Microsoft Store version 0.2.6.0 is submitted separately and updates through Microsoft Store after approval.
