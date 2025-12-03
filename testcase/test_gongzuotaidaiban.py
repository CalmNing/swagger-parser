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


class GongZuoTaiDaiBanTest:
    """工作台待办 相关接口测试"""

    def test_getTodo(self):
        """
        测试: 获取我的待办
        方法: get
        路径: /workbench/todo
        """
        url = BASE_URL + "/workbench/todo"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        # 查询参数
        params = {}
        params["resId"] = "test_string"
        params["sectionId"] = "test_string"
        params["type"] = "test_string"
        params["title"] = "test_string"
        params["todoStatus"] = "test_string"
        params["businessType"] = "test_string"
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

    def test_todoDetail(self):
        """
        测试: 获取消息详情
        方法: get
        路径: /workbench/todo/{id}
        """
        url = BASE_URL + "/workbench/todo/{id}"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        # 查询参数
        params = {}
        params["channel"] = "test_string"
        params["todoStatus"] = "test_string"
        
        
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

    def test_getTodoCount(self):
        """
        测试: 获取待办执行数量
        方法: get
        路径: /workbench/todo/todo-count
        """
        url = BASE_URL + "/workbench/todo/todo-count"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        # 查询参数
        params = {}
        params["type"] = "test_string"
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

    def test_getProjectModule(self):
        """
        测试: 获取当前用户有消息的项目和模块
        方法: get
        路径: /workbench/todo/project-and-bussinessType
        """
        url = BASE_URL + "/workbench/todo/project-and-bussinessType"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        # 查询参数
        params = {}
        params["type"] = "test_string"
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