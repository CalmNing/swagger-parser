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
from models.schema_models import GroupTaskQuery, GroupTaskQuerySimple, TaskInfoParam

class YiBuRenWuKuangJiaTest:
    """异步任务框架 相关接口测试"""

    def test_queryGroupTaskState(self):
        """
        测试: 通过groupKey查询任务信息，按时间倒序
        方法: post
        路径: /common/asy-task/group/state
        """
        url = BASE_URL + "/common/asy-task/group/state"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        payload = generate_mock_data_for_model(GroupTaskQuery)  # 生成模拟数据
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json=payload.dict(),
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_batchCancelByGroupKey(self):
        """
        测试: 批量取消任务,通过groupKey
        方法: post
        路径: /common/asy-task/group/cancel
        """
        url = BASE_URL + "/common/asy-task/group/cancel"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        payload = generate_mock_data_for_model(GroupTaskQuerySimple)  # 生成模拟数据
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json=payload.dict(),
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_commitTask(self):
        """
        测试: 提交任务
        方法: post
        路径: /common/asy-task/commit
        """
        url = BASE_URL + "/common/asy-task/commit"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        # 请求体使用模型
        payload = generate_mock_data_for_model(TaskInfoParam)  # 生成模拟数据
        
        
        # 发起请求
        response = requests.post(
            url,
            
            json=payload.dict(),
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_batchCommitTask(self):
        """
        测试: 批量提交任务
        方法: post
        路径: /common/asy-task/commit/batch
        """
        url = BASE_URL + "/common/asy-task/commit/batch"
        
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

    def test_cancelTaskById(self):
        """
        测试: 取消任务,通过taskId
        方法: post
        路径: /common/asy-task/cancel/{taskId}
        """
        url = BASE_URL + "/common/asy-task/cancel/{taskId}"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        
        # 路径参数
        url = url.replace("{taskId}", str("test_string"))
        
        # 发起请求
        response = requests.post(
            url,
            
            
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_batchCancelByTaskId(self):
        """
        测试: 批量取消任务,通过taskId
        方法: post
        路径: /common/asy-task/cancel/batch
        """
        url = BASE_URL + "/common/asy-task/cancel/batch"
        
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

    def test_queryTaskDetail(self):
        """
        测试: 查询任务详情
        方法: get
        路径: /common/asy-task/{taskId}
        """
        url = BASE_URL + "/common/asy-task/{taskId}"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        
        # 路径参数
        url = url.replace("{taskId}", str("test_string"))
        
        # 发起请求
        response = requests.get(
            url,
            
            
            headers=headers,
            timeout=TestConfig.TIMEOUT
        )
        
        # 基本断言 - 根据您的API期望进行自定义
        assert response.status_code in [200, 201, 204]

    def test_queryTaskState(self):
        """
        测试: 查询任务的进度
        方法: get
        路径: /common/asy-task/state/{taskId}
        """
        url = BASE_URL + "/common/asy-task/state/{taskId}"
        
        # 请求头
        headers = TestConfig.DEFAULT_HEADERS.copy()
        
        # 请求头参数
        headers["access-token"] = "test_string"
        
        
        
        # 路径参数
        url = url.replace("{taskId}", str("test_string"))
        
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