<img src="docs/project-cover.png" width="100%" alt="花灯图标工具 · Lantern Icon Kit">

**根据 PNG 文件和包名映射表构建 HWT 图标实验包。**

同一张图标可以关联多个应用或 Activity。[打包脚本](pack.py) 检查来源路径、目标重名和图片尺寸，在内存中构建图标压缩包，最后写入 HWT 文件。目标文件已存在时会停止，避免覆盖之前的构建结果。

![花灯图标工具预览](preview.png)

## 从两张图开始

把一个 PNG 映射到多个包名或 Activity 名，生成带有 `description.xml` 和嵌套 `icons` 压缩包的 HWT 实验文件。仓库自带两枚几何图标和三个虚构目标，可直接测试打包流程。

```sh
python -m pip install Pillow
python -m unittest
python pack.py sample.json daylight.hwt
```

在 [sample.json](sample.json) 中替换 `file` 和 `targets`。图片必须位于配置文件所在目录或子目录，使用不超过 2048 像素的正方形 PNG。重复目标、越界路径、空映射和已有输出文件都会被拒绝。

示例包没有真实应用映射，也没有商店上架所需的完整主题素材。不同系统版本的导入方式和资源命名可能不同，提交前应在目标设备及对应的主题工具中验证。

---

[黄震阳 · Walden](https://huangzhenyang.cn/)　·　[更多项目](https://github.com/pythonwalden)

此仓库未附开源许可证。商业使用或再分发请先联系作者取得授权。
