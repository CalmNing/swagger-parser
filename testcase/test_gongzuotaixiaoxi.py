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


class GongZuoTaiXiaoXiTest:
    """工作台消息 相关接口测试"""

    def test_messageDetail(self):
        """
        测试: 获取消息详情
        方法: get
        路径: /workbench/message/{id}
        """
        url = BASE_URL + "/workbench/message/{id}"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        # 查询参数
        params = {}
        params["readStatus"] = "test_string"
        
        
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

    def test_setRead(self):
        """
        测试: 设置已读
        方法: put
        路径: /workbench/message/{id}
        """
        url = BASE_URL + "/workbench/message/{id}"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        
        # 路径参数
        url = url.replace("{id}", str("test_string"))
        
        # 发起请求
        response = requests.put(
            url,
            
            
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_setAllMessageRead(self):
        """
        测试: 全部已读
        方法: put
        路径: /workbench/message/all-message
        """
        url = BASE_URL + "/workbench/message/all-message"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        # 查询参数
        params = {}
        params["channel"] = "test_string"
        
        
        
        # 发起请求
        response = requests.put(
            url,
            params=params,
            
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_getMessage(self):
        """
        测试: 获取我的消息
        方法: get
        路径: /workbench/message
        """
        url = BASE_URL + "/workbench/message"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        # 查询参数
        params = {}
        params["resId"] = "test_string"
        params["sectionId"] = "test_string"
        params["businessType"] = "test_string"
        params["readStatus"] = "test_string"
        params["channel"] = "test_string"
        params["startTime"] = "test_string"
        params["endTime"] = "test_string"
        params["pageNum"] = "test_string"
        params["pageSize"] = "test_string"
        params["includeTotal"] = True
        
        
        
        # 发起请求
        response = requests.get(
            url,
            params=params,
            
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_getProjectModule_1(self):
        """
        测试: 获取当前用户有消息的项目和模块
        方法: get
        路径: /workbench/message/project-and-bussinessType
        """
        url = BASE_URL + "/workbench/message/project-and-bussinessType"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        # 查询参数
        params = {}
        params["channel"] = "test_string"
        
        
        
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