import sys
import os
import logging
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# 配置基本日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

try:
    # 导入并运行主应用
    from main import app
    import uvicorn
    
    logger.info("成功导入应用")
    
    if __name__ == "__main__":
        logger.info("Starting server on port 8002...")
        uvicorn.run(app, host="127.0.0.1", port=8002)
except ImportError as e:
    logger.error(f"导入失败: {e}")
    import traceback
    traceback.print_exc()
except Exception as e:
    logger.error(f"启动服务器时出错: {e}")
    import traceback
    traceback.print_exc()