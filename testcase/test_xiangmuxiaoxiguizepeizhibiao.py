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
from models.schema_models import MessageRuleBatchCreateParam, MessageRuleBatchUpdateParam, MessageRuleParam, MessageRuleUpdateParam, MessageTemplateRuleQuery

class XiangMuXiaoXiGuiZePeiZhiBiaoTest:
    """项目消息规则配置表 相关接口测试"""

    def test_modify_1(self):
        """
        测试: 项目消息规则配置表修改
        方法: put
        路径: /message-rule/{id}
        """
        url = BASE_URL + "/message-rule/{id}"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        payload = generate_mock_data_for_model(MessageRuleUpdateParam)  # 生成模拟数据
        
        # 路径参数
        url = url.replace("{id}", str("test_string"))
        
        # 发起请求
        response = requests.put(
            url,
            
            json=payload.dict(),
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_detail_1(self):
        """
        测试: 项目消息规则配置表详情
        方法: get
        路径: /message-rule
        """
        url = BASE_URL + "/message-rule"
        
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

    def test_create_1(self):
        """
        测试: 项目消息规则配置表创建
        方法: post
        路径: /message-rule
        """
        url = BASE_URL + "/message-rule"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        payload = generate_mock_data_for_model(MessageRuleParam)  # 生成模拟数据
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json=payload.dict(),
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_queryVideoList(self):
        """
        测试: 视频项目消息规则配置表查询
        方法: post
        路径: /message-rule/video/list
        """
        url = BASE_URL + "/message-rule/video/list"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        payload = generate_mock_data_for_model(MessageTemplateRuleQuery)  # 生成模拟数据
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json=payload.dict(),
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_video_batch_update(self):
        """
        测试: 视频项目消息规则配置批量修改
        方法: post
        路径: /message-rule/video/batch-update
        """
        url = BASE_URL + "/message-rule/video/batch-update"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        payload = generate_mock_data_for_model(MessageRuleBatchUpdateParam)  # 生成模拟数据
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json=payload.dict(),
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_video_batch_create(self):
        """
        测试: 视频项目消息规则配置批量创建
        方法: post
        路径: /message-rule/video/batch-create
        """
        url = BASE_URL + "/message-rule/video/batch-create"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        payload = generate_mock_data_for_model(MessageRuleBatchCreateParam)  # 生成模拟数据
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json=payload.dict(),
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_queryVideoAIList(self):
        """
        测试: 视频AI项目消息规则配置表查询
        方法: post
        路径: /message-rule/video-ai/list
        """
        url = BASE_URL + "/message-rule/video-ai/list"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        payload = generate_mock_data_for_model(MessageTemplateRuleQuery)  # 生成模拟数据
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json=payload.dict(),
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_video_ai_batch_update(self):
        """
        测试: 视频AI项目消息规则配置批量修改
        方法: post
        路径: /message-rule/video-ai/batch-update
        """
        url = BASE_URL + "/message-rule/video-ai/batch-update"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        payload = generate_mock_data_for_model(MessageRuleBatchUpdateParam)  # 生成模拟数据
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json=payload.dict(),
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_video_ai_batch_create(self):
        """
        测试: 视频AI项目消息规则配置批量创建
        方法: post
        路径: /message-rule/video-ai/batch-create
        """
        url = BASE_URL + "/message-rule/video-ai/batch-create"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        payload = generate_mock_data_for_model(MessageRuleBatchCreateParam)  # 生成模拟数据
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json=payload.dict(),
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_queryMaterialList(self):
        """
        测试: 物料项目消息规则配置表查询
        方法: post
        路径: /message-rule/material/list
        """
        url = BASE_URL + "/message-rule/material/list"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        payload = generate_mock_data_for_model(MessageTemplateRuleQuery)  # 生成模拟数据
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json=payload.dict(),
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_material_batch_update(self):
        """
        测试: 物料项目消息规则配置批量修改
        方法: post
        路径: /message-rule/material/batch-update
        """
        url = BASE_URL + "/message-rule/material/batch-update"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        payload = generate_mock_data_for_model(MessageRuleBatchUpdateParam)  # 生成模拟数据
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json=payload.dict(),
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_material_batch_create(self):
        """
        测试: 物料项目消息规则配置批量创建
        方法: post
        路径: /message-rule/material/batch-create
        """
        url = BASE_URL + "/message-rule/material/batch-create"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        payload = generate_mock_data_for_model(MessageRuleBatchCreateParam)  # 生成模拟数据
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json=payload.dict(),
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_queryLaborList(self):
        """
        测试: 劳务项目消息规则配置表查询
        方法: post
        路径: /message-rule/labor/list
        """
        url = BASE_URL + "/message-rule/labor/list"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        payload = generate_mock_data_for_model(MessageTemplateRuleQuery)  # 生成模拟数据
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json=payload.dict(),
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_labor_batch_update(self):
        """
        测试: 劳务项目消息规则配置批量修改
        方法: post
        路径: /message-rule/labor/batch-update
        """
        url = BASE_URL + "/message-rule/labor/batch-update"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        payload = generate_mock_data_for_model(MessageRuleBatchUpdateParam)  # 生成模拟数据
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json=payload.dict(),
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_labor_batch_create(self):
        """
        测试: 劳务项目消息规则配置批量创建
        方法: post
        路径: /message-rule/labor/batch-create
        """
        url = BASE_URL + "/message-rule/labor/batch-create"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        payload = generate_mock_data_for_model(MessageRuleBatchCreateParam)  # 生成模拟数据
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json=payload.dict(),
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_delete_2(self):
        """
        测试: 项目消息规则配置表删除
        方法: get
        路径: /message-rule/delete/{ids}
        """
        url = BASE_URL + "/message-rule/delete/{ids}"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        
        # 路径参数
        url = url.replace("{ids}", str("test_string"))
        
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