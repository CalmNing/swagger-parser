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
from models.schema_models import AnnounceCatalogCreateParam, AnnounceInfoCreateParam, AnnounceInfoPageParam, AnnounceInfoUpdateParam, ExchangeSortParam, TopRecordParam

class TongZhiGongGaoTest:
    """通知公告 相关接口测试"""

    def test_update_1(self):
        """
        测试: 通知公告更新
        方法: post
        路径: /announce/update
        """
        url = BASE_URL + "/announce/update"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        payload = generate_mock_data_for_model(AnnounceInfoUpdateParam)  # 生成模拟数据
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json=payload.dict(),
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_top_1(self):
        """
        测试: 根据id置顶或者撤销置顶记录
        方法: post
        路径: /announce/top
        """
        url = BASE_URL + "/announce/top"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        payload = generate_mock_data_for_model(TopRecordParam)  # 生成模拟数据
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json=payload.dict(),
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_page_1(self):
        """
        测试: 通知公告列表返回
        方法: post
        路径: /announce/page
        """
        url = BASE_URL + "/announce/page"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        payload = generate_mock_data_for_model(AnnounceInfoPageParam)  # 生成模拟数据
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json=payload.dict(),
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_exchangeSort_1(self):
        """
        测试: 置换两个公告的排序
        方法: post
        路径: /announce/exchangeSort
        """
        url = BASE_URL + "/announce/exchangeSort"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        payload = generate_mock_data_for_model(ExchangeSortParam)  # 生成模拟数据
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json=payload.dict(),
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_removeBatch_1(self):
        """
        测试: 批量删除有效数据
        方法: post
        路径: /announce/delete
        """
        url = BASE_URL + "/announce/delete"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json={},
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_catalogExchangeSort_1(self):
        """
        测试: 置换两个公告类别的排序
        方法: post
        路径: /announce/catalog/exchangeSort
        """
        url = BASE_URL + "/announce/catalog/exchangeSort"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        payload = generate_mock_data_for_model(ExchangeSortParam)  # 生成模拟数据
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json=payload.dict(),
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_deleteCatalog_1(self):
        """
        测试: 公告类型删除
        方法: post
        路径: /announce/catalog/delete/{id}
        """
        url = BASE_URL + "/announce/catalog/delete/{id}"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        
        # 路径参数
        url = url.replace("{id}", str(123))
        
        # 发起请求
        response = requests.post(
            url,
            
            
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_addCatalog_1(self):
        """
        测试: 公告类型新增
        方法: post
        路径: /announce/catalog/add
        """
        url = BASE_URL + "/announce/catalog/add"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        payload = generate_mock_data_for_model(AnnounceCatalogCreateParam)  # 生成模拟数据
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json=payload.dict(),
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_add_1(self):
        """
        测试: 通知公告新增
        方法: post
        路径: /announce/add
        """
        url = BASE_URL + "/announce/add"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        payload = generate_mock_data_for_model(AnnounceInfoCreateParam)  # 生成模拟数据
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json=payload.dict(),
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_findById_1(self):
        """
        测试: 获取详情
        方法: get
        路径: /announce/id/{id}
        """
        url = BASE_URL + "/announce/id/{id}"
        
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

    def test_getCatalogList_1(self):
        """
        测试: 公告类型列表返回
        方法: get
        路径: /announce/catalog
        """
        url = BASE_URL + "/announce/catalog"
        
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


if __name__ == "__main__":
    pytest.main([__file__, "-v"])