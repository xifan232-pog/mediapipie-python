# 🎥 Multi-MediaPipe OpenCV Vision App

基于 **PySide6** 与 **MediaPipe / OpenCV** 开发的多功能实时计算机视觉交互应用。本项目将多种 AI 视觉感知算法（人脸识别、全身姿态、手部关键点、人脸网格、人像分割、3D 物体检测等）集成到了一个直观的图形用户界面（GUI）中，支持摄像头实时画面切换与动态推理展示。

## ✨ 项目特性

- **🖥️ PySide6 界面集成**：摒弃复杂的命令行，提供简洁美观的桌面 GUI 操作体验。
- **⚡ 实时交互处理**：基于 `QTimer` 刷帧机制，避免界面卡顿，实现流畅的摄像头画面采集与算法推理。
- **🧩 8 种 AI 视觉模式一键切换**：
- ![image-20260722165730146](C:\Users\lenovo\AppData\Roaming\Typora\typora-user-images\image-20260722165730146.png)
  1. **Haar 人脸识别 (`detect`)**：基于经典的 OpenCV Haar 级联分类器，并在识别框上方动态绘制中文标注。
  2. **人脸检测 (`face`)**：基于 MediaPipe Face Detection，快速定位人脸及其 6 个基础特征点。
  3. **全身整体检测 (`entity`)**：基于 MediaPipe Holistic，同时对面部轮廓与人体姿态骨架进行融合识别。
  4. **手部关键点 (`hands`)**：基于 MediaPipe Hands，支持双手的 21 个手部关节点和连线绘制。
  5. **细粒度人脸网格 (`wang`)**：基于 MediaPipe Face Mesh，绘制包含面部拓扑、轮廓及虹膜的高精度网格。
  6. **人像背景分割 (`fenge`)**：基于 MediaPipe Selfie Segmentation，将抠出的人像实时融合至自定义灰色背景中。
  7. **人体姿态骨架 (`pipe`)**：基于 MediaPipe Pose，专注于单人 33 个姿态关键点的追踪与绘制。
  8. **3D 物体识别 (`goods`)**：基于 MediaPipe Objectron，可检测特定物体（如鞋子）的 2D/3D 边界框与坐标轴。

## 🛠️ 环境依赖与安装

请确保您的运行环境为 **Python 3.8+**。

### 1. 克隆或下载本项目

Bash

```
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

### 2. 安装依赖包

依赖的 Python 第三方库包括：`opencv-python`、`mediapipe`、`PySide6`、`Pillow` 和 `numpy`。建议在虚拟环境中运行：

Bash

```
pip install opencv-python mediapipe PySide6 Pillow numpy
```

## 📁 目录结构说明

Plaintext

```
├── haar/
│   └── haarcascade_frontalface_alt2.xml   # OpenCV Haar 人脸检测模型文件
├── multmp.py                              # PySide6 生成的 UI 布局代码文件
├── test1.py                               # 项目主程序 (包含业务逻辑与界面事件绑定)
└── README.md                              # 项目说明文档
```

> **注意事项**：
>
> 1. 请确保 `./haar/haarcascade_frontalface_alt2.xml` 模型文件路径正确，否则 Haar 人脸检测模式将无法正常工作。
> 2. 中文绘制使用了 Windows 系统的华文沪线字体 (`C:/Windows/Fonts/STHUPO.TTF`)。如非 Windows 系统，代码会自动降级使用默认字体。

## 🚀 运行说明

在终端中执行主程序 `test1.py`：

Bash

```
python test1.py
```

### 操作指南：

1. **启动摄像头**：点击 **『打开』** 按钮启动本地摄像头（默认以 Haar 人脸检测模式开启）。
2. **切换功能模式**：在摄像头运行状态下，点击界面上的其他按钮（如 `人脸`、`实体`、`手部`、`网格`、`分割`、`姿态`、`物品`），画面将无缝切换至对应算法的实时效果。
3. **关闭摄像头**：再次点击 **『打开』** 按钮（或关闭窗口）即可停止摄像头采集并清空画面。

## 💻 技术栈

- **GUI 框架**：[PySide6 (Qt for Python)](https://doc.qt.io/qtforpython/)
- **图像处理**：[OpenCV-Python](https://www.google.com/search?q=https://opencv.org/) & [Pillow (PIL)](https://www.google.com/search?q=https://python-pillow.org/)
- **AI/ML 框架**：[Google MediaPipe](https://mediapipe.dev/)
- **数值计算**：[NumPy](https://numpy.org/)