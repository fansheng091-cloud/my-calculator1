

这是一个用于学习现代版本控制系统（Git）的Python计算器项目。

通过开发这个简单的命令行计算器，系统学习Git的核心操作，包括：
- 本地仓库管理（init, add, commit, log）
- 分支策略（branch, checkout, merge）
- 图形界面客户端（GitKraken）
- 远程仓库协作（GitHub, push, remote）


基础计算功能 (v1.0):
* 加法运算
* 减法运算  
* 乘法运算
* 除法运算（含除零保护）

增强功能 (v2.0):
* 用户交互输入界面
* 百分比计算功能
* 输入错误处理
* 美观的分隔线输出
* 工具函数模块 (utils.py)

环境要求:
- Python 3.6 或更高版本
- Git 2.0 或更高版本

运行步骤:
1. 确保安装了Python 3.x
2. 打开命令行，进入项目目录
3. 运行命令: python calculator.py
4. 按提示输入两个数字
5. 查看计算结果
6. 可选择使用百分比计算功能

练习1: 命令行Git操作 [已完成]
- 仓库初始化 (git init)
- 基础配置 (git config --global user.name/email)
- 文件暂存与提交 (git add, git commit -m)
- 查看提交历史 (git log --oneline)
- 创建和合并分支 (git branch, git checkout, git merge)
- 解决合并冲突
- 打标签 (git tag -a v1.0)

练习2: GitKraken图形界面 [已完成]
- GUI客户端基础操作
- 可视化提交图谱 (Commit Graph)
- 拖拽合并分支 (Drag-and-drop merge)
- 创建标签 v2.0

练习3: GitHub远程仓库 [已完成]
- 创建GitHub远程仓库
- 添加远程地址 (git remote add origin)
- 推送代码到GitHub (git push)
- 本地与远程同步验证



v2.0 - 2026-04-09
- 添加百分比计算功能
- 完成GitKraken图形界面练习
- 成功推送到GitHub远程仓库
- 标签: v2.0

v1.0 - 2026-04-09  
- 实现基础四则运算
- 完成命令行Git基础操作练习
- 添加用户交互界面
- 标签: v1.0
