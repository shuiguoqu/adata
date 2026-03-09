# -*- coding: utf-8 -*-
"""
@desc: adata
@author: 1nchaos
@time: 2023/4/4
"""
# -*- coding: utf-8 -*-

import logging

from adata.__version__ import __version__
from adata.bond import bond
from adata.common.utils.rate_limiter import rate_limiter
from adata.common.utils.sunrequests import SunProxy
from adata.fund import fund
from adata.sentiment import sentiment
from adata.stock import stock


def version():
    return __version__


def proxy(is_proxy=False, ip: str = None, proxy_url: str = None):
    """
    设置请求代理
    :param is_proxy: 是否启用代理，默认：否
    :param ip: 代理ip地址；格式样例：192.123.123.4:4568
    :param proxy_url: 能获取到代理的url，返回格式必须和ip一样
    """
    SunProxy.set('is_proxy', is_proxy)
    SunProxy.set('ip', ip)
    SunProxy.set('proxy_url', proxy_url)
    return


def set_rate_limit(domain: str = None, requests_per_minute: int = None, enable: bool = None):
    """
    设置请求频率限制

    :param domain: 域名，例如 'eastmoney.com'；如果为None，则设置默认频率限制
    :param requests_per_minute: 每分钟最大请求次数；默认30次/分钟
    :param enable: 是否启用频率限制，默认True

    使用示例：
        # 设置默认频率限制为每分钟30次
        adata.set_rate_limit(requests_per_minute=30)

        # 为特定域名设置频率限制
        adata.set_rate_limit(domain='eastmoney.com', requests_per_minute=20)

        # 禁用频率限制
        adata.set_rate_limit(enable=False)

        # 启用频率限制
        adata.set_rate_limit(enable=True)
    """
    if enable is not None:
        if enable:
            rate_limiter.enable()
        else:
            rate_limiter.disable()

    if requests_per_minute is not None:
        if domain:
            rate_limiter.set_limit(domain, requests_per_minute)
        else:
            rate_limiter.set_default_limit(requests_per_minute)


# set up logging
logger = logging.getLogger("adata")


def set_logger():
    format_string = "%(asctime)s - %(levelname)s - %(message)s"
    formatter = logging.Formatter(format_string, datefmt="%Y-%m-%dT%H:%M:%S")
    handler = logging.StreamHandler()
    handler.setFormatter(formatter)

    logger.addHandler(handler)


set_logger()
