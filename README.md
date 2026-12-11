# Local ML Workbench

一个在本地使用的机器学习与文档阅读工作台，面向环境、水务与能碳学习。

- **机器学习实验**：进入 [ml-labs](ml-labs/README.md)，先读[26 节原创课程](ml-labs/course/COURSE.md)，再运行分类、跨站回归和逐时负荷／光伏三个原创合成实验。实验与聊天助手分别安装，不需要 Ollama 才能运行案例。
- **本地文档助手**：保留原有的 Ollama 命令行聊天和网页 PDF 问答。运行方法见下方。
- **数据与许可**：仓库不含私有论文、用户文件、训练数据集或模型权重。学习资料只提供链接和出处；原始代码采用 [MIT](LICENSE)。

## Local Qwen Assistant：运行指南

在 macOS 上通过 Ollama 和 Python 运行本地 Qwen3.5 助手。

## 功能

- 本地运行，不消耗 API 积分
- 网页聊天界面和终端聊天界面
- 上传一个或多个 PDF 后进行总结和问答
- 回答论文问题时提示文件名和页码
- 默认关闭深度思考，提高日常问答速度
- PDF、聊天内容和模型文件均不上传到 GitHub

## 准备

1. 安装并打开 [Ollama](https://ollama.com/download/mac)。
2. 下载 Qwen3.5：

```bash
ollama pull qwen3.5:9b
```

3. 确认 Python 3 已安装：

```bash
python3 --version
```

## 网页版（推荐）

首次使用：

```bash
git clone https://github.com/lishengwang92-droid/local-qwen-assistant.git
cd local-qwen-assistant
python3 -m pip install -r requirements.txt
python3 -m streamlit run web_app.py --server.address 127.0.0.1
```

浏览器会自动打开本地网页。上传 PDF 后，可以询问研究目的、研究方法、主要结果、结论和局限性。

如果仓库已经下载过，只需：

```bash
cd ~/local-qwen-assistant
git pull
python3 -m pip install -r requirements.txt
python3 -m streamlit run web_app.py --server.address 127.0.0.1
```

## 终端版

```bash
cd ~/local-qwen-assistant
python3 chat.py
```

终端命令：

- `/think`：开启或关闭深度思考
- `/clear`：清空当前对话
- `/exit`：退出程序

## 隐私与限制

- Ollama 的本地 API 默认运行在 `http://localhost:11434`。
- 上传的 PDF 只在当前程序内存中读取，不写入仓库。
- 扫描版 PDF 如果没有可提取文字，需要先进行 OCR。
- 当前版本采用轻量文本检索，适合个人论文阅读；重要结论仍需回到原文核对。

## 项目范围与本地使用

这个小工具在本地调用 Ollama 做终端聊天和网页 PDF 问答。检索使用文本关键词和简短片段，不执行 OCR；页码是 PDF 页序，未必与打印页码相同。模型的回答里显示文件名和页码不等于信息已核验。下载 Ollama 或模型、安装依赖需要联网；目标是让后续模型请求发往本机接口。

在本机使用网页界面时，建议只监听回环地址：
```bash
python3 -m streamlit run web_app.py --server.address 127.0.0.1
```
不要把它直接部署到公网或共享不受信任的机器。反馈问题时请使用合成或公开可分享的 PDF，不要发个人文件、聊天记录、API 密钥或其他隐私内容。

## 许可证

仓库代码采用 [MIT License](LICENSE)。Ollama、模型权重及依赖按各自条款使用；用户文件不属于此许可证的授权范围。
