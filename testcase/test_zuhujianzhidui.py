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
from models.schema_models import SystemConfigKvSaveOrUpdateParam

class ZuHuJianZhiDuiTest:
    """租户键值对 相关接口测试"""

    def test_getValuesByKeys(self):
        """
        测试: 查询KV字典的value值(批量)
        方法: post
        路径: /tenant/kv/{type}/values
        """
        url = BASE_URL + "/tenant/kv/{type}/values"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        
        # 路径参数
        url = url.replace("{type}", str("test_string"))
        
        # 发起请求
        response = requests.post(
            url,
            
            json={},
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_saveOrUpdateKV(self):
        """
        测试: 添加/更新KV字典
        方法: post
        路径: /tenant/kv/saveOrUpdate
        """
        url = BASE_URL + "/tenant/kv/saveOrUpdate"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        payload = generate_mock_data_for_model(SystemConfigKvSaveOrUpdateParam)  # 生成模拟数据
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json=payload.dict(),
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_delete(self):
        """
        测试: 删除KV字典
        方法: post
        路径: /tenant/kv/delete/{type}/{key}
        """
        url = BASE_URL + "/tenant/kv/delete/{type}/{key}"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        
        # 路径参数
        url = url.replace("{type}", str("test_string"))
        url = url.replace("{key}", str("test_string"))
        
        # 发起请求
        response = requests.post(
            url,
            
            
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_getValueByKey(self):
        """
        测试: 查询KV字典的value值
        方法: get
        路径: /tenant/kv/{type}/{key}
        """
        url = BASE_URL + "/tenant/kv/{type}/{key}"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        
        # 路径参数
        url = url.replace("{type}", str("test_string"))
        url = url.replace("{key}", str("test_string"))
        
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