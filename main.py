from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
import logging
import traceback
from routes import app as routes_app

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# 创建 FastAPI 应用
app = FastAPI(title="腾讯云 COS FastAPI Demo", 
              description="基于 FastAPI 的腾讯云对象存储 COS 对接示例",
              version="1.0.0")

# 包含路由
app.include_router(routes_app)

# 全局异常处理
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """全局异常处理"""
    logger.error(f"全局异常: {str(exc)}")
    logger.error(f"异常详情: {traceback.format_exc()}")
    
    return JSONResponse(
        status_code=500,
        content={
            "message": "服务器内部错误",
            "detail": str(exc) if not isinstance(exc, HTTPException) else exc.detail
        }
    )

@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    """HTTP 异常处理"""
    logger.warning(f"HTTP 异常: {exc.status_code} - {exc.detail}")
    
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "message": exc.detail
        }
    )

@app.get("/", summary="健康检查")
async def health_check():
    """健康检查接口"""
    return {"message": "腾讯云 COS FastAPI Demo 正常运行", "status": "healthy"}

@app.get("/info", summary="应用信息")
async def app_info():
    """获取应用信息"""
    return {
        "app_name": "腾讯云 COS FastAPI Demo",
        "version": "1.0.0",
        "description": "基于 FastAPI 的腾讯云对象存储 COS 对接示例"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)