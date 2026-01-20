FROM node:18-alpine

WORKDIR /app

# 复制 package files
COPY package*.json ./

# 安装依赖
RUN npm install

# 复制应用代码
COPY . .

# 暴露端口
EXPOSE 3000

# 运行应用
CMD ["npm", "run", "dev", "--", "--host"]