import os
import logging
from qcloud_cos import CosConfig
from qcloud_cos import CosS3Client
from config import TENCENT_COS_SECRET_ID, TENCENT_COS_SECRET_KEY, TENCENT_COS_REGION, FULL_BUCKET_NAME, CONFIG_VALID

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class COSClient:
    def __init__(self):
        if not CONFIG_VALID:
            raise ValueError("腾讯云 COS 配置不完整，请检查环境变量设置")
        
        # 初始化 COS 客户端配置
        self.secret_id = TENCENT_COS_SECRET_ID
        self.secret_key = TENCENT_COS_SECRET_KEY
        self.region = TENCENT_COS_REGION
        self.bucket = FULL_BUCKET_NAME  # 使用完整的存储桶名称
        
        # 创建配置对象
        self.config = CosConfig(
            Region=self.region,
            SecretId=self.secret_id,
            SecretKey=self.secret_key
        )
        
        # 创建客户端对象
        self.client = CosS3Client(self.config)
        
        logger.info(f"COS 客户端初始化成功，存储桶: {self.bucket}")

    def get_client(self):
        """获取 COS 客户端实例"""
        return self.client
    
    def get_bucket(self):
        """获取存储桶名称"""
        return self.bucket

# 创建全局 COS 客户端实例
try:
    cos_client = COSClient()
    client = cos_client.get_client()
    bucket = cos_client.get_bucket()
except Exception as e:
    logger.error(f"COS 客户端初始化失败: {e}")
    cos_client = None
    client = None
    bucket = None