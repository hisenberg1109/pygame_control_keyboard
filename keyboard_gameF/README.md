🎮 Pygame Control Keyboard

A Personal Python & Pygame Learning Project | Python 与 Pygame 个人学习项目

"简体中文" (#简体中文) | "English" (#english)

---

简体中文

# 📖 项目简介

这是一个基于 Python 和 Pygame 开发的个人学习项目，主要用于记录我在学习 Python 游戏开发过程中的代码实践与技术探索。

项目从基础的键盘输入和角色移动开始，逐步尝试实现角色动画、跳跃、重力模拟、平台碰撞检测以及子弹系统等功能。

本仓库不仅保存游戏代码，也记录了不同开发阶段的尝试、修改与迭代过程。

项目定位：个人学习记录（Personal Learning Repository）

# ✨ 已实现与探索的功能

根据当前仓库中的代码，主要涉及以下内容：

- Keyboard Control（键盘控制）：使用键盘控制角色移动。
- Character Movement（角色移动）：实现角色的水平移动。
- Jump Mechanics（跳跃机制）：通过重力和速度模拟角色跳跃。
- Gravity Simulation（重力模拟）：实现简单的重力效果。
- Collision Detection（碰撞检测）：使用 Pygame Sprite 碰撞检测实现平台交互。
- Character Animation（角色动画）：尝试实现角色待机和移动动画。
- Bullet System（子弹系统）：尝试实现子弹生成、移动和销毁。
- Sound Effects（音效）：在游戏过程中添加音效。

注意：这些功能分布在不同的代码版本中，并非每个脚本都包含全部功能。

# 🛠️ 技术栈

技术| 用途
Python| 核心编程语言
Pygame| 游戏开发框架
Git| 代码版本管理
GitHub| 项目托管与学习记录

# 📂 项目目录结构

> [!NODE]
pygame_control_keyboard/
│
├── keyboard_gameF/       # 游戏相关文件夹
│
├── game.py               # 游戏开发代码
├── game1.py              # 早期开发版本
├── game2.py              # 开发过程中的代码迭代
├── game3.py              # 开发过程中的代码迭代
├── keyboard_game.py      # 键盘控制与游戏逻辑
├── keybord.py            # 早期键盘控制练习
│
└── README.md             # 项目说明文档


说明：以上为仓库根目录结构。不同脚本代表不同阶段的实验与练习，具体功能请参考对应源代码。

# 🚀 环境配置与运行

1. 环境要求

- Python 3.x
- Pygame
- Windows / Linux / macOS

2. 克隆项目

git clone https://github.com/Felixes09/pygame_control_keyboard.git

进入项目目录：

cd pygame_control_keyboard

3. 安装依赖

pip install pygame

4. 运行程序

例如：

python game.py

也可以尝试运行其他练习版本：

python game1.py
python game2.py
python game3.py
python keyboard_game.py

注意： 部分程序依赖背景图片、角色动画图片和音频文件。运行前需要确保相关资源文件存在，并且文件路径与代码中的相对路径一致。

# 🎮 键盘操作

以下为当前部分代码中使用的按键：

按键| 功能
A| 向左移动
D| 向右移动
Space| 跳跃
C| 发射子弹（部分版本）

📚 学习内容

通过这个项目，我主要练习和探索了：

- Python 面向对象编程
- Pygame 游戏循环
- 键盘事件与实时输入
- Sprite 精灵类与精灵组
- 角色动画与帧更新
- 重力、速度与跳跃机制
- 碰撞检测
- 游戏资源加载与文件路径管理

🗺️ 后续开发计划

- [ ] 优化项目文件结构
- [ ] 完善角色移动与跳跃机制
- [ ] 优化角色动画系统
- [ ] 完善子弹系统
- [ ] 增加敌人和更多游戏元素
- [ ] 完善碰撞检测
- [ ] 优化游戏资源管理
- [ ] 添加游戏截图与演示

👨‍💻 作者

Felix

GitHub: "@Felixes09" (https://github.com/Felixes09)

本项目主要用于个人学习、代码实践与开发经验积累。

---

English

# 📖 Introduction

This is a personal learning project built with Python and Pygame.

It documents my journey of learning Python game development through practical coding exercises and iterative experiments.

Starting with basic keyboard input and character movement, the project gradually explores character animation, jumping mechanics, gravity simulation, platform collision detection, and a simple bullet system.

This repository serves as both a collection of code experiments and a record of my development progress.

Project Type: Personal Learning Repository

# ✨ Features & Experiments

The current codebase explores the following features:

- Keyboard Control: Control character movement using keyboard input.
- Character Movement: Implement horizontal movement.
- Jump Mechanics: Simulate jumping using velocity and gravity.
- Gravity Simulation: Implement basic gravity behavior.
- Collision Detection: Use Pygame Sprite collision detection for platform interactions.
- Character Animation: Experiment with idle and running animations.
- Bullet System: Explore bullet creation, movement, and removal.
- Sound Effects: Add sound effects to gameplay.

These features are implemented across different development versions and may not all be available in every script.

# 🛠️ Technologies

Technology| Purpose
Python| Core programming language
Pygame| Game development framework
Git| Version control
GitHub| Code hosting and project tracking

# 📂 Project Structure
> [!NODE]
pygame_control_keyboard/
│
├── keyboard_gameF/
├── game.py
├── game1.py
├── game2.py
├── game3.py
├── keyboard_game.py
├── keybord.py
└── README.md

Each Python script represents a different stage of development or an individual experiment.

# 🚀 Installation & Usage

Requirements

- Python 3.x
- Pygame

Clone the Repository

git clone https://github.com/Felixes09/pygame_control_keyboard.git
cd pygame_control_keyboard

Install Dependencies

pip install pygame

Run the Project

python game.py

Other development versions can be executed individually:

python game1.py
python game2.py
python game3.py
python keyboard_game.py

Note: Some scripts require external image and audio assets. Make sure the required resources are available at the paths specified in the source code.

# 🎮 Controls

Key| Action
A| Move Left
D| Move Right
Space| Jump
C| Shoot Bullets (Some Versions)

# 📚 Learning Objectives

This project helps me practice and explore:

- Python Object-Oriented Programming
- Pygame Game Loops
- Keyboard Events and Real-Time Input
- Sprite Classes and Sprite Groups
- Character Animation
- Gravity and Jump Physics
- Collision Detection
- Asset Loading and File Path Management

# 🗺️ Future Improvements

- [ ] Improve project structure
- [ ] Refine character movement and jumping
- [ ] Improve the animation system
- [ ] Enhance the bullet system
- [ ] Add enemies and more gameplay elements
- [ ] Improve collision detection
- [ ] Organize game assets
- [ ] Add screenshots and gameplay demonstrations

# 👨‍💻 Author

Felix

GitHub: "@Felixes09" (https://github.com/Felixes09)

This repository is maintained as a personal learning project to document my progress in Python and Pygame development.

---

Learning by coding, improving through practice.