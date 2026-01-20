# LangChain Ollama AI 助手

这是一个使用 LangChain 调用 Ollama 本地模型的全栈应用程序，包含 FastAPI 后端和 Vue3 前端。

## 项目结构

```
ollama-chat-app/
├── backend/              # FastAPI 后端
│   ├── main.py           # 主应用文件
│   ├── models/           # 模型相关代码
│   │   └── chat_model.py # 聊天模型封装
│   ├── config/           # 配置文件
│   │   └── settings.py   # 应用设置
│   ├── requirements.txt  # Python 依赖
│   └── Dockerfile       # 后端 Docker 配置
├── frontend/             # Vue3 前端
│   ├── src/
│   │   ├── components/
│   │   ├── App.vue      # 主组件
│   │   └── main.js      # 入口文件
│   ├── package.json     # Node 依赖
│   ├── vite.config.js   # Vite 配置
│   └── Dockerfile       # 前端 Docker 配置
├── .env                 # 环境变量
├── docker-compose.yml   # Docker Compose 配置
└── README.md            # 本文件
```

## 运行项目

### 方法一：使用 Docker Compose（推荐）

1. 确保已安装 Docker 和 Docker Compose
2. 在项目根目录下运行：
```bash
docker-compose up
```
3. 访问以下地址：
   - 前端界面：http://localhost:3000
   - 后端 API 文档：http://localhost:8000/docs

### 方法二：本地运行

#### 后端设置：

1. 安装 Python 依赖：
```bash
cd backend
pip install -r requirements.txt
```

2. 确保 Ollama 已安装并运行：
```bash
# 下载并安装 Ollama
# 然后拉取模型（例如 mistral）
ollama pull mistral
```

3. 运行后端服务：
```bash
cd backend
python main.py
```

#### 前端设置：

1. 安装 Node.js 依赖：
```bash
cd frontend
npm install
```

2. 运行前端开发服务器：
```bash
npm run dev
```

## 使用说明

1. 确保 Ollama 服务正在运行且已下载至少一个模型
2. 启动后端服务（FastAPI）
3. 启动前端服务（Vue3）
4. 在浏览器中访问前端界面
5. 在输入框中输入问题，点击发送即可与 AI 模型对话

## 技术栈

- **后端**: FastAPI, LangChain, Ollama
- **前端**: Vue3, Vite, Axios
- **部署**: Docker, Docker Compose

## 环境变量

- `OLLAMA_BASE_URL`: Ollama 服务地址，默认为 http://localhost:11434
- `MODEL_NAME`: 使用的模型名称，默认为 mistral