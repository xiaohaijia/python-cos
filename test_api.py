import requests
import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 测试配置
BASE_URL = "http://127.0.0.1:8000"
TEST_FILE_PATH = "test_file.txt"
TEST_FILE_CONTENT = "这是一个测试文件的内容"

def test_health_check():
    """测试健康检查接口"""
    print("测试健康检查接口...")
    response = requests.get(f"{BASE_URL}/")
    print(f"状态码: {response.status_code}")
    print(f"响应内容: {response.json()}")
    print()

def test_app_info():
    """测试应用信息接口"""
    print("测试应用信息接口...")
    response = requests.get(f"{BASE_URL}/info")
    print(f"状态码: {response.status_code}")
    print(f"响应内容: {response.json()}")
    print()

def test_upload_file():
    """测试文件上传接口"""
    print("测试文件上传接口...")
    # 创建测试文件
    with open(TEST_FILE_PATH, "w", encoding="utf-8") as f:
        f.write(TEST_FILE_CONTENT)
    
    # 上传文件
    with open(TEST_FILE_PATH, "rb") as f:
        files = {"file": (TEST_FILE_PATH, f, "text/plain")}
        response = requests.post(f"{BASE_URL}/upload/", files=files)
    
    print(f"状态码: {response.status_code}")
    print(f"响应内容: {response.json()}")
    print()
    
    # 清理测试文件
    os.remove(TEST_FILE_PATH)
    
    return response.json().get("filename")

def test_list_files():
    """测试文件列表接口"""
    print("测试文件列表接口...")
    response = requests.get(f"{BASE_URL}/list/")
    print(f"状态码: {response.status_code}")
    print(f"响应内容: {response.json()}")
    print()

def test_download_file(filename):
    """测试文件下载接口"""
    if not filename:
        print("没有文件可下载")
        return
    
    print("测试文件下载接口...")
    response = requests.get(f"{BASE_URL}/download/{filename}")
    
    if response.status_code == 200:
        # 保存下载的文件
        downloaded_file = f"downloaded_{filename}"
        with open(downloaded_file, "wb") as f:
            f.write(response.content)
        print(f"文件已下载并保存为: {downloaded_file}")
        
        # 验证文件内容
        with open(downloaded_file, "r", encoding="utf-8") as f:
            content = f.read()
            print(f"下载文件内容: {content}")
        
        # 清理下载的文件
        os.remove(downloaded_file)
    else:
        print(f"下载失败，状态码: {response.status_code}")
        print(f"错误信息: {response.text}")
    print()

def test_delete_file(filename):
    """测试文件删除接口"""
    if not filename:
        print("没有文件可删除")
        return
    
    print("测试文件删除接口...")
    response = requests.delete(f"{BASE_URL}/delete/{filename}")
    print(f"状态码: {response.status_code}")
    print(f"响应内容: {response.json()}")
    print()

def run_all_tests():
    """运行所有测试"""
    print("开始 API 测试")
    print("=" * 50)
    
    # 测试健康检查和应用信息
    test_health_check()
    test_app_info()
    
    # 测试文件上传
    uploaded_filename = test_upload_file()
    
    # 测试文件列表
    test_list_files()
    
    # 测试文件下载
    test_download_file(uploaded_filename)
    
    # 测试文件删除
    test_delete_file(uploaded_filename)
    
    print("API 测试完成")

if __name__ == "__main__":
    run_all_tests()