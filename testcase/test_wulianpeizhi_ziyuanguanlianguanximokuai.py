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
from models.schema_models import IotDeviceRelationRequest

class WuLianPeiZhi-ZiYuanGuanLianGuanXiMoKuaiTest:
    """物联配置-资源关联关系模块 相关接口测试"""

    def test_bind(self):
        """
        测试: 关系绑定
        方法: post
        路径: /iot/device/relation/ent/appconfig/iotdevice/bind
        """
        url = BASE_URL + "/iot/device/relation/ent/appconfig/iotdevice/bind"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        payload = generate_mock_data_for_model(IotDeviceRelationRequest)  # 生成模拟数据
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json=payload.dict(),
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_listByDeviceId(self):
        """
        测试: 根据物联配置id获取资源id列表
        方法: get
        路径: /iot/device/relation/list/resid/{deviceId}
        """
        url = BASE_URL + "/iot/device/relation/list/resid/{deviceId}"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        
        # 路径参数
        url = url.replace("{deviceId}", str(123))
        
        # 发起请求
        response = requests.get(
            url,
            
            
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_listByResId_1(self):
        """
        测试: 根据资源id获取配置信息列表
        方法: get
        路径: /iot/device/relation/list/deviceId/{resId}
        """
        url = BASE_URL + "/iot/device/relation/list/deviceId/{resId}"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        
        # 路径参数
        url = url.replace("{resId}", str(123))
        
        # 发起请求
        response = requests.get(
            url,
            
            
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_deleteIotDeviceRelation(self):
        """
        测试: 根据物联配置id删除绑定关系
        方法: delete
        路径: /iot/device/relation/delete/{deviceId}
        """
        url = BASE_URL + "/iot/device/relation/delete/{deviceId}"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        
        # 路径参数
        url = url.replace("{deviceId}", str(123))
        
        # 发起请求
        response = requests.delete(
            url,
            
            
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])