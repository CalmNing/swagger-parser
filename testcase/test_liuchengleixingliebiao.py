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


class LiuChengLeiXingLieBiaoTest:
    """流程类型列表 相关接口测试"""

    def test_dataDictionaryList(self):
        """
        测试: 获取所有类型列表树
        方法: get
        路径: /process/type
        """
        url = BASE_URL + "/process/type"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        # 查询参数
        params = {}
        params["dataType"] = "test_string"
        params["type"] = "test_string"
        params["sysModuleCode"] = "test_string"
        params["appType"] = "test_string"
        
        
        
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