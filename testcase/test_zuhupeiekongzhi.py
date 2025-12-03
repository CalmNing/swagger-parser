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


class ZuHuPeiEKongZhiTest:
    """租户配额控制 相关接口测试"""

    def test_removeLaborTenant(self):
        """
        测试: 移除拥有劳务功能模块的租户
        方法: post
        路径: /tenant-quota/remove-auth-labor-tenant
        """
        url = BASE_URL + "/tenant-quota/remove-auth-labor-tenant"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        # 查询参数
        params = {}
        params["tenantId"] = 123
        
        
        
        # 发起请求
        response = requests.post(
            url,
            params=params,
            
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_addLaborTenant(self):
        """
        测试: 新增拥有劳务功能模块的租户
        方法: post
        路径: /tenant-quota/add-auth-labor-tenant
        """
        url = BASE_URL + "/tenant-quota/add-auth-labor-tenant"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        # 查询参数
        params = {}
        params["tenantId"] = 123
        
        
        
        # 发起请求
        response = requests.post(
            url,
            params=params,
            
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_canGetLabor(self):
        """
        测试: 租户是否拥有劳务功能模块
        方法: get
        路径: /tenant-quota/can-get-labor/{tenantId}
        """
        url = BASE_URL + "/tenant-quota/can-get-labor/{tenantId}"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        
        # 路径参数
        url = url.replace("{tenantId}", str(123))
        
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