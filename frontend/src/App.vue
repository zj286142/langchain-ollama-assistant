<template>
  <div id="app">
    <div class="header">
      <h1>LangChain Ollama 聊天应用</h1>
    </div>
    
    <div class="chat-container">
      <div class="models-selector">
        <label>选择模型: </label>
        <select v-model="selectedModel" @change="changeModel">
          <option v-for="model in availableModels" :key="model" :value="model">
            {{ model }}
          </option>
        </select>
      </div>
      
      <div class="messages" ref="messagesContainer">
        <div 
          v-for="(msg, index) in messages" 
          :key="index" 
          :class="['message', msg.type === 'human' ? 'user-message' : 'ai-message']"
        >
          <strong>{{ msg.type === 'human' ? '你:' : '助手:' }}</strong> 
          {{ msg.content }}
        </div>
        <div v-if="isLoading" class="message ai-message loading">
          <strong>助手:</strong> 正在思考...
        </div>
      </div>
      
      <div class="input-area">
        <input 
          v-model="userInput" 
          @keyup.enter="sendMessage" 
          placeholder="输入您的消息..." 
          :disabled="isLoading"
        />
        <button @click="sendMessage" :disabled="isLoading">
          {{ isLoading ? '发送中...' : '发送' }}
        </button>
      </div>
    </div>
  </div>
</template>

<script>
import axios from 'axios'

export default {
  name: 'App',
  data() {
    return {
      userInput: '',
      messages: [],
      isLoading: false,
      availableModels: [],
      selectedModel: ''
    }
  },
  mounted() {
    this.getAvailableModels();
  },
  updated() {
    // 自动滚动到底部
    this.$nextTick(() => {
      const container = this.$refs.messagesContainer;
      if (container) {
        container.scrollTop = container.scrollHeight;
      }
    });
  },
  methods: {
    async getAvailableModels() {
      try {
        const response = await axios.get('/api/models');
        this.availableModels = response.data.models;
        if (this.availableModels.length > 0) {
          this.selectedModel = this.availableModels[0];
        }
      } catch (error) {
        console.error('获取模型列表失败:', error);
        // 默认模型列表
        this.availableModels = ['mistral', 'llama2', 'codellama'];
        this.selectedModel = 'mistral';
      }
    },
    async sendMessage() {
      if (!this.userInput.trim() || this.isLoading) {
        return;
      }

      // 添加用户消息到历史
      const userMessage = {
        type: 'human',
        content: this.userInput
      };
      this.messages.push(userMessage);

      // 清空输入框
      const inputToSend = this.userInput;
      this.userInput = '';
      this.isLoading = true;

      try {
        // 发送请求到后端
        const response = await axios.post('/api/chat', {
          message: inputToSend,
          history: this.formatHistory()
        });

        // 添加AI回复到历史
        const aiMessage = {
          type: 'ai',
          content: response.data.response
        };
        this.messages.push(aiMessage);
      } catch (error) {
        console.error('发送消息失败:', error);
        const errorMessage = {
          type: 'ai',
          content: '抱歉，发生错误，请稍后重试。'
        };
        this.messages.push(errorMessage);
      } finally {
        this.isLoading = false;
      }
    },
    formatHistory() {
      // 格式化历史消息以符合后端要求
      return this.messages
        .filter(msg => msg.type === 'human' || msg.type === 'ai')
        .map(msg => {
          if (msg.type === 'human') {
            return { human: msg.content };
          } else {
            return { ai: msg.content };
          }
        });
    },
    changeModel() {
      // 模型切换功能（未来扩展）
      console.log('切换到模型:', this.selectedModel);
    }
  }
}
</script>