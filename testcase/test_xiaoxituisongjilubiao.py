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
from models.schema_models import MessagePushLogPageQuery

class XiaoXiTuiSongJiLuBiaoTest:
    """消息推送记录表 相关接口测试"""

    def test_queryResult_1(self):
        """
        测试: 消息推送记录表分页查询
        方法: post
        路径: /message-push-log/page
        """
        url = BASE_URL + "/message-push-log/page"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        payload = generate_mock_data_for_model(MessagePushLogPageQuery)  # 生成模拟数据
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json=payload.dict(),
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_detail_2(self):
        """
        测试: 消息推送记录表详情
        方法: get
        路径: /message-push-log
        """
        url = BASE_URL + "/message-push-log"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        # 查询参数
        params = {}
        params["id"] = "test_string"
        
        
        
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