from fastapi import APIRouter, File, UploadFile, HTTPException, Query
from fastapi.responses import StreamingResponse
import logging
from typing import List
from cos_client import client, bucket
import io

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 使用 APIRouter 替代 FastAPI
app = APIRouter(prefix="", tags=["cos"])

@app.post("/upload/", summary="上传文件")
async def upload_file(file: UploadFile = File(...)):
    """
    上传文件到腾讯云 COS
    
    - **file**: 要上传的文件
    """
    try:
        # 读取文件内容
        contents = await file.read()
        
        # 上传到 COS
        response = client.put_object(
            Bucket=bucket,
            Body=contents,
            Key=file.filename,
            EnableMD5=False
        )
        
        logger.info(f"文件 {file.filename} 上传成功")
        
        return {
            "filename": file.filename,
            "content_type": file.content_type,
            "message": "文件上传成功",
            "etag": response.get("ETag")
        }
    except Exception as e:
        logger.error(f"文件上传失败: {e}")
        raise HTTPException(status_code=500, detail=f"文件上传失败: {str(e)}")

@app.get("/download/{file_name}", summary="下载文件")
async def download_file(file_name: str):
    """
    从腾讯云 COS 下载文件
    
    - **file_name**: 要下载的文件名
    """
    try:
        # 从 COS 下载文件
        response = client.get_object(
            Bucket=bucket,
            Key=file_name
        )
        
        # 获取文件内容
        file_content = response["Body"].get_raw_stream().read()
        
        # 返回文件流
        return StreamingResponse(
            io.BytesIO(file_content),
            media_type="application/octet-stream",
            headers={"Content-Disposition": f"attachment; filename={file_name}"}
        )
    except Exception as e:
        logger.error(f"文件下载失败: {e}")
        raise HTTPException(status_code=500, detail=f"文件下载失败: {str(e)}")

@app.delete("/delete/{file_name}", summary="删除文件")
async def delete_file(file_name: str):
    """
    从腾讯云 COS 删除文件
    
    - **file_name**: 要删除的文件名
    """
    try:
        # 从 COS 删除文件
        response = client.delete_object(
            Bucket=bucket,
            Key=file_name
        )
        
        logger.info(f"文件 {file_name} 删除成功")
        
        return {
            "filename": file_name,
            "message": "文件删除成功"
        }
    except Exception as e:
        logger.error(f"文件删除失败: {e}")
        raise HTTPException(status_code=500, detail=f"文件删除失败: {str(e)}")

@app.get("/list/", summary="获取文件列表")
async def list_files(prefix: str = Query(None, description="文件前缀过滤")):
    """
    获取腾讯云 COS 中的文件列表
    
    - **prefix**: 可选，文件名前缀过滤条件
    """
    try:
        # 获取文件列表
        response = client.list_objects(
            Bucket=bucket,
            Prefix=prefix or ""
        )
        
        # 处理文件列表
        files = []
        if "Contents" in response:
            for content in response["Contents"]:
                files.append({
                    "name": content["Key"],
                    "size": content["Size"],
                    "last_modified": content["LastModified"],
                    "etag": content["ETag"]
                })
        
        logger.info(f"获取到 {len(files)} 个文件")
        
        return {
            "files": files,
            "count": len(files)
        }
    except Exception as e:
        logger.error(f"获取文件列表失败: {e}")
        raise HTTPException(status_code=500, detail=f"获取文件列表失败: {str(e)}")