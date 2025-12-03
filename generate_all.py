#!/usr/bin/env python3
"""
统一生成脚本，用于同时生成模型文件和接口测试文件

使用新的swagger_parser架构
"""

import sys
import os
import shutil
from pathlib import Path

# 将项目根目录添加到Python路径中
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from swagger_parser import Generator
from swagger_parser.core.models import GenerationConfig


def generate_all(input_source,
                 output_json_path=None,
                 output_py_path='models/schema_models.py',
                 output_test_dir='testcase'):
    """
    根据OpenAPI规范同时生成Pydantic模型和API测试文件

    参数:
        input_source (str): OpenAPI规范的文件路径或URL
        output_json_path (str): 输出JSON文件的路径（可选，如果提供则生成中间JSON文件）
        output_py_path (str): 输出Python模型文件的路径，默认为 'models/schema_models.py'
        output_test_dir (str): 输出测试文件目录的路径
    """
    try:
        # 解析输出路径
        output_base = Path('generated')
        models_path = Path(output_py_path)
        tests_path = Path(output_test_dir)

        # 如果提供了自定义路径，使用自定义路径
        if len(sys.argv) > 3:
            models_path = Path(sys.argv[3])
            output_base = models_path.parent
        if len(sys.argv) > 4:
            tests_path = Path(sys.argv[4])

        # 创建生成器实例
        generator = Generator()

        # 创建配置
        config = GenerationConfig(
            input_source=input_source,
            output_dir=output_base,
            models_output_file=str(models_path),
            tests_output_dir=str(tests_path),
            generate_json=bool(output_json_path)
        )

        # 生成所有内容
        print("开始生成模型文件和API测试文件...")
        result = generator.generate_all(
            input_source,
            str(output_base),
            str(models_path),
            str(tests_path)
        )

        if result.success:
            print(f"✅ 所有文件生成完成! (耗时: {result.execution_time:.2f}s)")
            print(f"📁 生成的文件:")
            for file_path in result.files_generated:
                print(f"  - {file_path}")

            if result.warnings:
                print(f"⚠️  警告信息 ({len(result.warnings)}个):")
                for warning in result.warnings:
                    print(f"  - {warning}")
        else:
            print(f"❌ 生成失败 (耗时: {result.execution_time:.2f}s)")
            print(f"🚨 错误信息 ({len(result.errors)}个):")
            for error in result.errors:
                print(f"  - {error}")
            sys.exit(1)

        # 复制配置文件到测试目录（向后兼容）
        print("\n复制配置文件到测试目录...")
        test_config_dir = Path(tests_path)
        if test_config_dir.exists():
            if os.path.exists('test_config.py'):
                shutil.copy('test_config.py', str(test_config_dir))
                print(f"  - 已复制 test_config.py 到 {test_config_dir}")

            if os.path.exists('.env'):
                shutil.copy('.env', str(test_config_dir))
                print(f"  - 已复制 .env 到 {test_config_dir}")

    except Exception as e:
        print(f"❌ 生成过程中出现错误: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    # 默认输入源
    input_source = 'data.json'

    # 检查是否提供了不同的源作为命令行参数
    if len(sys.argv) > 1:
        input_source = sys.argv[1]

    # 处理自定义输出路径（如果提供）
    output_json_path = None  # 默认不生成JSON文件
    output_py_path = 'models/schema_models.py'
    output_test_dir = 'testcase'

    if len(sys.argv) > 2:
        output_json_path = sys.argv[2]

    if len(sys.argv) > 3:
        output_py_path = sys.argv[3]

    if len(sys.argv) > 4:
        output_test_dir = sys.argv[4]

    generate_all(input_source, output_json_path, output_py_path, output_test_dir)