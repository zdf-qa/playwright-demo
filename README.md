# 基于 Playwright + Pytest 的 Web 端到端自动化测试项目

## 📌 项目简介
本项目是一个针对 Web 应用的 UI 自动化测试 Demo，采用 Page Object (PO) 设计模式，通过 Playwright 驱动浏览器，Pytest 组织测试用例。

## 🛠️ 技术栈
- 编程语言: Python 3.13
- 自动化工具: Playwright 1.65
- 测试框架: Pytest 9.2
- 报告生成: Allure (集成中)

## 🚀 如何运行
1. 克隆项目并进入目录
2. 安装依赖: `pip install -r requirements.txt`
3. 安装浏览器: `playwright install`
4. 运行测试: `pytest test_demo.py --headed`

## 📂 目录结构
- `test_demo.py`: 包含百度搜索功能的自动化测试用例
- `requirements.txt`: 项目依赖包清单