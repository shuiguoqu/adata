# -*- coding: utf-8 -*-
"""
测试频率限制功能
"""

import time
import sys
import os

# 直接导入sunrequests模块
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'adata', 'common', 'utils'))
from sunrequests import sun_requests as requests

# 测试同一域名的请求频率限制
def test_rate_limit():
    print("测试频率限制功能...")
    start_time = time.time()
    domain = "api.example.com"
    
    # 设置测试域名的限制为10次/分钟
    requests.set_rate_limit(domain, 10)
    
    # 发送11个请求，应该在第11个请求时被限制
    for i in range(1, 12):
        print(f"发送第{i}个请求...")
        # 使用模拟URL，不实际发送请求
        try:
            response = requests.request('get', f"https://{domain}/test")
        except Exception as e:
            # 忽略请求失败的错误，只关注频率限制
            pass
        print(f"请求{i}完成，耗时: {time.time() - start_time:.2f}秒")
        start_time = time.time()
    
    print("测试完成")

if __name__ == "__main__":
    test_rate_limit()
