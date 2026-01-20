import requests
import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
MODEL_NAME = os.getenv("MODEL_NAME", "mistral")

def test_ollama_connection():
    print(f"测试Ollama连接: {OLLAMA_BASE_URL}")
    
    # 测试API连接
    try:
        response = requests.get(f"{OLLAMA_BASE_URL}/api/tags")
        print(f"API连接状态: {response.status_code}")
        if response.status_code == 200:
            models = response.json()
            print("可用模型:")
            for model in models.get('models', []):
                print(f"  - {model['name']}")
            
            # 检查指定模型是否存在
            model_names = [model['name'] for model in models.get('models', [])]
            if MODEL_NAME in model_names:
                print(f"\n✓ 模型 {MODEL_NAME} 存在")
            else:
                print(f"\n✗ 模型 {MODEL_NAME} 不存在。可用模型: {model_names}")
        else:
            print(f"API连接失败: {response.text}")
    except Exception as e:
        print(f"连接Ollama失败: {e}")

if __name__ == "__main__":
    test_ollama_connection()