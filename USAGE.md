# 使用说明

## 环境配置

1. 复制 [.env.example](.env.example) 文件并重命名为 `.env`
2. 在 `.env` 文件中填写你的腾讯云 COS 凭证信息：
   - `TENCENT_COS_SECRET_ID`: 你的腾讯云密钥 ID
   - `TENCENT_COS_SECRET_KEY`: 你的腾讯云密钥 Key
   - `TENCENT_COS_REGION`: 你的 COS 存储桶所在区域 (例如: ap-beijing)
   - `TENCENT_COS_BUCKET`: 你的 COS 存储桶名称 (不包含 Appid)
   - `TENCENT_COS_APPID`: 你的腾讯云 Appid (非常重要，用于构造完整的存储桶名称)

注意：存储桶名称格式应为 `<bucketname>-<appid>`，程序会自动构造完整的存储桶名称。

## 启动应用

```bash
# 安装依赖
pip install -r requirements.txt

# 启动应用
uvicorn main:app --reload
```

或者直接运行:
```bash
python main.py
```

## API 接口说明

### 1. 健康检查
- **URL**: `GET /`
- **描述**: 检查应用是否正常运行

### 2. 应用信息
- **URL**: `GET /info`
- **描述**: 获取应用基本信息

### 3. 上传文件
- **URL**: `POST /upload/`
- **描述**: 上传文件到腾讯云 COS
- **参数**: `file` (文件)
- **示例**: 
  ```bash
  curl -X POST "http://127.0.0.1:8000/upload/" -F "file=@your_file.txt"
  ```

### 4. 下载文件
- **URL**: `GET /download/{file_name}`
- **描述**: 从腾讯云 COS 下载文件
- **参数**: `file_name` (文件名)
- **示例**:
  ```bash
  curl -X GET "http://127.0.0.1:8000/download/your_file.txt" -o downloaded_file.txt
  ```

### 5. 删除文件
- **URL**: `DELETE /delete/{file_name}`
- **描述**: 从腾讯云 COS 删除文件
- **参数**: `file_name` (文件名)
- **示例**:
  ```bash
  curl -X DELETE "http://127.0.0.1:8000/delete/your_file.txt"
  ```

### 6. 文件列表
- **URL**: `GET /list/`
- **描述**: 获取腾讯云 COS 中的文件列表
- **参数**: `prefix` (可选，文件名前缀过滤)
- **示例**:
  ```bash
  curl -X GET "http://127.0.0.1:8000/list/"
  curl -X GET "http://127.0.0.1:8000/list/?prefix=test"
  ```

## API 文档

启动应用后，可以通过以下地址访问自动生成的 API 文档：

- **Swagger UI**: http://127.0.0.1:8000/docs
- **ReDoc**: http://127.0.0.1:8000/redoc

## 运行测试

```bash
python test_api.py
```

## 项目结构

```
.
├── .env                 # 环境变量配置文件
├── .env.example         # 环境变量示例文件
├── config.py            # 配置加载模块
├── cos_client.py        # COS 客户端初始化
├── main.py              # 应用主入口
├── routes.py            # API 路由定义
├── test_api.py          # API 测试脚本
├── requirements.txt     # 项目依赖
├── README.md            # 项目说明
└── USAGE.md             # 使用说明
```