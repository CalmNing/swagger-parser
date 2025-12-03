import requests
import json
import pytest
from typing import Dict, Any
import sys

# 将项目根目录添加到Python路径中
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import os
from swagger_parser.utils import generate_mock_data_for_model
from test_config import TestConfig

# 服务器URL
BASE_URL = TestConfig.BASE_URL

# 模型导入
from models.schema_models import FilePreviewPostParam

class WenJianCunChuRestJieKouTest:
    """文件存储rest接口 相关接口测试"""

    def test_previewUrl(self):
        """
        测试: 申请预览地址
        方法: post
        路径: /preview/url
        """
        url = BASE_URL + "/preview/url"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        payload = generate_mock_data_for_model(FilePreviewPostParam)  # 生成模拟数据
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json=payload.dict(),
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_applyPreviewUrls(self):
        """
        测试: 申请预览地址
        方法: post
        路径: /file/v2/preview-url
        """
        url = BASE_URL + "/file/v2/preview-url"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json={},
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_applyPreviewUrlsByPdsDoc(self):
        """
        测试: 申请预览地址（迁移自pdsdoc，兼容参数和响应）
        方法: post
        路径: /file/v1/preview-url
        """
        url = BASE_URL + "/file/v1/preview-url"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json={},
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_applyUploadUrl(self):
        """
        测试: 申请上传地址
        方法: post
        路径: /file/upload-url
        """
        url = BASE_URL + "/file/upload-url"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json={},
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_makeBucket(self):
        """
        测试: 设置文件公开访问
        方法: post
        路径: /file/public-visit
        """
        url = BASE_URL + "/file/public-visit"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json={},
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_listFileTask(self):
        """
        测试: 批量查询文件任务状态
        方法: post
        路径: /file/list-task
        """
        url = BASE_URL + "/file/list-task"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json={},
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_applyDownLoadUrl(self):
        """
        测试: 申请下载地址
        方法: post
        路径: /file/download-url
        """
        url = BASE_URL + "/file/download-url"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json={},
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])