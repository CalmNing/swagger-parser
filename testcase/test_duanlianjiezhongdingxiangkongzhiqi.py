import requests
import json
import pytest
import sys
import os
from typing import Dict, Any
from swagger_parser.utils import generate_mock_data_for_model
from test_config import TestConfig

# 将项目根目录添加到Python路径中
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# 服务器URL
BASE_URL = TestConfig.BASE_URL


class DuanLianJieZhongDingXiangKongZhiQiTest:
    """短链接重定向控制器 相关接口测试"""

    def test_generalAccess(self):
        """
        测试: 短链接，302重定向到原始长链接
        方法: get
        路径: /link-access/{mappingKey}
        """
        url = BASE_URL + "/link-access/{mappingKey}"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        
        # 路径参数
        url = url.replace("{mappingKey}", str("test_string"))
        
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