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


class YongHuYouQuanXianDeXiangMu、MoKuaiTest:
    """用户有权限的项目、模块 相关接口测试"""

    def test_getAuthModelInfo(self):
        """
        测试: 根据功能模块获取当前用户有权限的项目列表
        方法: get
        路径: /mobile/app/auth/project/{moduleId}
        """
        url = BASE_URL + "/mobile/app/auth/project/{moduleId}"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        
        # 路径参数
        url = url.replace("{moduleId}", str("test_string"))
        
        # 发起请求
        response = requests.get(
            url,
            
            
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_getAuthModel(self):
        """
        测试: 获取当前用户有权限的所有模块
        方法: get
        路径: /mobile/app/auth/module
        """
        url = BASE_URL + "/mobile/app/auth/module"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        
        
        # 发起请求
        response = requests.get(
            url,
            
            
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])