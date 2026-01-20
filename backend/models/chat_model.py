from langchain_community.llms import Ollama
from langchain_core.callbacks import CallbackManager, StreamingStdOutCallbackHandler
from typing import Dict, Any, List
from config.settings import settings
import requests
import logging

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class OllamaChatModel:
    def __init__(self):
        # 测试Ollama服务是否可用
        if not self._test_connection():
            logger.warning(f"Ollama服务在 {settings.ollama_base_url} 不可用")
        
        self.llm = Ollama(
            base_url=settings.ollama_base_url,
            model=settings.model_name,
            callback_manager=CallbackManager([StreamingStdOutCallbackHandler()])
        )
    
    def _test_connection(self) -> bool:
        """
        测试与Ollama服务的连接
        """
        try:
            response = requests.get(f"{settings.ollama_base_url}/api/tags")
            return response.status_code == 200
        except Exception as e:
            logger.error(f"连接Ollama服务失败: {e}")
            return False
    
    def chat(self, message: str, history: List[Dict[str, str]] = None) -> str:
        """
        与Ollama模型进行对话
        :param message: 用户输入的消息
        :param history: 对话历史记录
        :return: 模型回复
        """
        if history is None:
            history = []
        
        try:
            # 将历史记录转换为提示的一部分
            prompt = self._build_prompt(message, history)
            response = self.llm.invoke(prompt)
            return response
        except Exception as e:
            logger.error(f"调用Ollama模型失败: {e}")
            return f"抱歉，模型暂时无法响应: {str(e)}"
    
    def _build_prompt(self, message: str, history: List[Dict[str, str]] = None) -> str:
        """
        构建提示词，包含对话历史
        """
        if history is None:
            history = []
        
        # 组合历史消息
        full_prompt = ""
        for item in history:
            # 确保数据结构正确
            if isinstance(item, dict):
                if 'human' in item and 'ai' in item:
                    full_prompt += f"用户: {item['human']}\n助手: {item['ai']}\n"
                elif 'user' in item and 'assistant' in item:
                    full_prompt += f"用户: {item['user']}\n助手: {item['assistant']}\n"
                elif 'role' in item and 'content' in item:
                    role = '用户' if item['role'] == 'human' else '助手'
                    full_prompt += f"{role}: {item['content']}\n"
            
        full_prompt += f"用户: {message}\n助手: "
        
        return full_prompt
    
    def get_available_models(self) -> List[str]:
        """
        获取可用的模型列表
        """
        import requests
        try:
            response = requests.get(f"{settings.ollama_base_url}/api/tags")
            if response.status_code == 200:
                models_data = response.json()
                return [model['name'] for model in models_data.get('models', [])]
            else:
                # 如果API调用失败，返回默认列表
                return [settings.model_name, "llama2", "codellama", "phi"]
        except Exception as e:
            logger.error(f"获取模型列表失败: {e}")
            return [settings.model_name, "llama2", "codellama", "phi"]