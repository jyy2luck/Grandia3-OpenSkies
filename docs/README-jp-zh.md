# 格兰蒂亚 III Open Skies v1.0.11 日版汉化

Windows x64 发布包支持编号为 `SLPM-65976` 和 `SLPM-65977` 的指定日版汉化镜像。

## 启动

1. 解压 ZIP 到独立目录。将现有的 `disc1.iso` 和 `disc2.iso` 放到 `Grandia3.exe` 旁边，也可以在启动时选择镜像并保留原来的文件位置。
2. 首次从第一张盘启动。在第一张盘末尾用游戏内记忆卡存档，然后按 F1，在「系统」中选择「切换光盘（重启）」，并再次确认。
3. 迁移旧版进度时，将旧版的 `memcards` 目录复制到新程序旁边。旧版即时存档的兼容性未验证。

F1 打开设置，F3 切换实验性 60 帧，F5 和 F9 保存和读取本版即时存档。原有高清材质可继续放在程序旁边的 `textures` 目录。

此构建提供中文界面和过场字幕。尚未移植的美版专用设置包括过场快进、黑边补丁、放大对话框、遇敌开关、战斗奖励倍率和镜头速度。更新通过替换此分支的发布包完成。

## 从源码构建

准备 Python 3、`build.py` 指定的 LLVM-MinGW 和 Ninja，然后执行：

```powershell
python tools/prepare_jp_zh.py "D:\games\Grandia3\disc1.iso" "D:\games\Grandia3\disc2.iso"
python build.py --jp-zh
```

输出为 `build/jp-zh-release/Grandia3.exe`。打包时加入 `LICENSE`、本说明和旧汉化包中的 `lang/payload_subs.tsv`。
