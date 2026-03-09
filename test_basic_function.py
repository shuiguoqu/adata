# -*- coding: utf-8 -*-
"""
测试基本功能是否正常
"""

import sys
import os

# 直接导入sunrequests模块
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'adata', 'common', 'utils'))
from sunrequests import sun_requests as requests

# 测试基本请求功能
def test_basic_request():
    print("测试基本请求功能...")
    try:
        # 发送一个简单的请求
        response = requests.request('get', 'https://www.baidu.com')
        print(f"请求成功，状态码: {response.status_code}")
        print("测试完成")
    except Exception as e:
        print(f"测试失败: {e}")

if __name__ == "__main__":
    test_basic_request()
