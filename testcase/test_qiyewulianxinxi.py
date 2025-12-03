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
from models.schema_models import CheckConfigVO, IotDeviceAddRequest, IotDevicePageRequest, IotDeviceUpdateRequest

class QiYeWuLianXinXiTest:
    """企业物联信息 相关接口测试"""

    def test_listByResId(self):
        """
        测试: 根据资源id获取物联配置信息
        方法: post
        路径: /iot/device/ent/appconfig/iotdevice/view/bind/{resId}
        """
        url = BASE_URL + "/iot/device/ent/appconfig/iotdevice/view/bind/{resId}"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        
        # 路径参数
        url = url.replace("{resId}", str(123))
        
        # 发起请求
        response = requests.post(
            url,
            
            
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_listLubanIotByResId(self):
        """
        测试: 根据资源id获取鲁班智慧工地配置信息
        方法: post
        路径: /iot/device/ent/appconfig/iotdevice/view/bind/luban-things/{resId}
        """
        url = BASE_URL + "/iot/device/ent/appconfig/iotdevice/view/bind/luban-things/{resId}"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        
        # 路径参数
        url = url.replace("{resId}", str(123))
        
        # 发起请求
        response = requests.post(
            url,
            
            
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_pageIotDevice(self):
        """
        测试: 分页接口
        方法: post
        路径: /iot/device/ent/appconfig/iotdevice/page-view
        """
        url = BASE_URL + "/iot/device/ent/appconfig/iotdevice/page-view"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        payload = generate_mock_data_for_model(IotDevicePageRequest)  # 生成模拟数据
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json=payload.dict(),
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_updateIotDevice(self):
        """
        测试: 编辑接口
        方法: post
        路径: /iot/device/ent/appconfig/iotdevice/edit
        """
        url = BASE_URL + "/iot/device/ent/appconfig/iotdevice/edit"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        payload = generate_mock_data_for_model(IotDeviceUpdateRequest)  # 生成模拟数据
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json=payload.dict(),
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_checkConfig(self):
        """
        测试: 检查配置
        方法: post
        路径: /iot/device/ent/appconfig/iotdevice/check-config
        """
        url = BASE_URL + "/iot/device/ent/appconfig/iotdevice/check-config"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        payload = generate_mock_data_for_model(CheckConfigVO)  # 生成模拟数据
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json=payload.dict(),
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_saveIotDevice(self):
        """
        测试: 新增接口
        方法: post
        路径: /iot/device/ent/appconfig/iotdevice/add
        """
        url = BASE_URL + "/iot/device/ent/appconfig/iotdevice/add"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        payload = generate_mock_data_for_model(IotDeviceAddRequest)  # 生成模拟数据
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json=payload.dict(),
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_getIotDeviceById(self):
        """
        测试: 详情接口
        方法: get
        路径: /iot/device/ent/appconfig/iotdevice/view/{id}
        """
        url = BASE_URL + "/iot/device/ent/appconfig/iotdevice/view/{id}"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        
        # 路径参数
        url = url.replace("{id}", str(123))
        
        # 发起请求
        response = requests.get(
            url,
            
            
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_deleteIotDevice(self):
        """
        测试: 删除接口
        方法: delete
        路径: /iot/device/ent/appconfig/iotdevice/delete
        """
        url = BASE_URL + "/iot/device/ent/appconfig/iotdevice/delete"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        # 查询参数
        params = {}
        params["ids"] = "example_value"
        
        
        
        # 发起请求
        response = requests.delete(
            url,
            params=params,
            
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_tokenValidation(self):
        """
        测试: 智慧工地token认证接口
        方法: get
        路径: /iot/device/luban-things/token/validation
        """
        url = BASE_URL + "/iot/device/luban-things/token/validation"
        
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

    def test_tokenValidation_3(self):
        """
        测试: 智慧工地token认证接口
        方法: put
        路径: /iot/device/luban-things/token/validation
        """
        url = BASE_URL + "/iot/device/luban-things/token/validation"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        
        
        # 发起请求
        response = requests.put(
            url,
            
            
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_tokenValidation_2(self):
        """
        测试: 智慧工地token认证接口
        方法: post
        路径: /iot/device/luban-things/token/validation
        """
        url = BASE_URL + "/iot/device/luban-things/token/validation"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        
        
        # 发起请求
        response = requests.post(
            url,
            
            
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_tokenValidation_5(self):
        """
        测试: 智慧工地token认证接口
        方法: delete
        路径: /iot/device/luban-things/token/validation
        """
        url = BASE_URL + "/iot/device/luban-things/token/validation"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        
        
        # 发起请求
        response = requests.delete(
            url,
            
            
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_tokenValidation_4(self):
        """
        测试: 智慧工地token认证接口
        方法: patch
        路径: /iot/device/luban-things/token/validation
        """
        url = BASE_URL + "/iot/device/luban-things/token/validation"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        
        
        # 发起请求
        response = requests.patch(
            url,
            
            
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])