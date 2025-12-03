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


class GongZuoTaiChaoSongTest:
    """工作台抄送 相关接口测试"""

    def test_getCopy(self):
        """
        测试: 获取抄送
        方法: get
        路径: /workbench/copy
        """
        url = BASE_URL + "/workbench/copy"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        # 查询参数
        params = {}
        params["resId"] = "test_string"
        params["sectionId"] = "test_string"
        params["title"] = "test_string"
        params["businessType"] = "test_string"
        params["readStatus"] = "test_string"
        params["channel"] = "test_string"
        params["startTime"] = "test_string"
        params["endTime"] = "test_string"
        params["pageNum"] = "test_string"
        params["pageSize"] = "test_string"
        params["includeTotal"] = True
        params["type"] = "test_string"
        
        
        
        # 发起请求
        response = requests.get(
            url,
            params=params,
            
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_todoDetail_1(self):
        """
        测试: 获取抄送详情
        方法: get
        路径: /workbench/copy/{id}
        """
        url = BASE_URL + "/workbench/copy/{id}"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        # 查询参数
        params = {}
        params["channel"] = "test_string"
        
        
        # 路径参数
        url = url.replace("{id}", str("test_string"))
        
        # 发起请求
        response = requests.get(
            url,
            params=params,
            
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])