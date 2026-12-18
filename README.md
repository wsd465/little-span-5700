# 拱桥搭好了 · Little Span

**儿童积木材质与光影特写**　/　BB-0546　/　60 秒　/　1920 × 1080　/　24 fps

[观看 720p 审片](https://raw.githubusercontent.com/wsd465/little-span-5700/main/BB-0546/08_preview/Little_Span_60s_review.mp4)　·　[下载 1080p 成片](https://github.com/wsd465/little-span-5700/releases/download/BB0546-v1/Little_Span_60s_1080p24.mp4)　·　[灯位对照](BB-0546/08_preview/Light_test.jpg)　·　[使用授权](BB-0546/02_assets/权属与授权附件.md)

![从散落的积木到钟楼桥，六镜首中尾画面](BB-0546/08_preview/Contact.jpg)

## 审看与编辑

先看 10–20 秒横梁表面的扫光，再看 20–30 秒的漆面特写。第 4 镜用控制骨骼搭起钟楼，第 5 镜环绕一周。末镜的挡板落下后，红球穿过桥洞。[验收记录](BB-0546/验收记录.md)列出了灯位、环绕角度和刚体复算方法。

直接下载仓库即可查看六份可编辑镜头、程序材质、内嵌刚体缓存、配乐、分镜表与小样。使用 Blender 4.5.3 LTS 打开 BB-0546/01_project 下的文件。完整剪辑依赖 1440 张原始图序，请按下节恢复。

## 完整恢复

请使用本页工程包或固定版本仓库 ZIP。发布页底部自动生成的 Source code 指向早期版本，缺少工程文件。

146 个恢复文件已逐项核对大小及 SHA-256。[发布页](https://github.com/wsd465/little-span-5700/releases/tag/BB0546-v1)提供 144 个独立图序 ZIP、同机位对照包和 1080p 成片。下载总量约 11.86 GB，建议预留 35 GB 空间。每个图序包含连续 10 帧，原始 16 位 PNG 保持不变。

下载并解压[工程包](https://github.com/wsd465/little-span-5700/releases/download/BB0546-v1/Little_Span_Core_v1_1.zip)或当前主分支 ZIP，在包含 restore.py 的目录运行以下命令。使用 Python 3.11 或更高版本，无需安装第三方依赖。重新执行可跳过已取齐且校验正确的分卷。

    python restore.py ./restored

已经下载全部发布文件时，可离线指定分卷目录。

    python restore.py ./restored --parts-dir ./downloads

完成后打开 restored/BB-0546/05_edit/Little_Span.blend。目录结构和镜头编辑方法见[工程说明](BB-0546/README.md)。完整文件清单见 [manifest.json](BB-0546/manifest.json)。18 幅核对图取自同名正式帧，恢复工具会自动复制。

## 复验

    blender -b --factory-startup --python-exit-code 1 -P portable_check.py -- ./restored/BB-0546

制作端已用本地分卷在同机新目录复验。[恢复记录](audit/restore.txt)　·　[七份工程重开记录](audit/checks.txt)　·　[分卷摘要](Volumes.sha256)　·　[素材清单](BB-0546/02_assets/BOM.csv)

公开下载供核验，授权范围与生效条件见项目附件。
