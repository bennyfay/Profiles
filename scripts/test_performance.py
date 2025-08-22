#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
性能测试脚本
测试优化后的配置文件性能
"""

import time
import subprocess
import requests
from pathlib import Path

def test_dns_resolution():
    """测试DNS解析性能"""
    print("🔍 测试DNS解析性能...")
    
    test_domains = [
        "www.google.com",
        "www.github.com",
        "www.youtube.com",
        "www.netflix.com"
    ]
    
    for domain in test_domains:
        start_time = time.time()
        try:
            result = subprocess.run(['nslookup', domain], 
                                  capture_output=True, text=True, timeout=10)
            end_time = time.time()
            if result.returncode == 0:
                print(f"✅ {domain}: {(end_time - start_time)*1000:.2f}ms")
            else:
                print(f"❌ {domain}: 解析失败")
        except Exception as e:
            print(f"❌ {domain}: {e}")

def test_connectivity():
    """测试网络连接性能"""
    print("🌐 测试网络连接性能...")
    
    test_urls = [
        "http://www.gstatic.com/generate_204",
        "https://www.google.com",
        "https://www.github.com"
    ]
    
    for url in test_urls:
        start_time = time.time()
        try:
            response = requests.get(url, timeout=10)
            end_time = time.time()
            if response.status_code == 200:
                print(f"✅ {url}: {(end_time - start_time)*1000:.2f}ms")
            else:
                print(f"⚠️ {url}: HTTP {response.status_code}")
        except Exception as e:
            print(f"❌ {url}: {e}")

def main():
    print("🚀 开始性能测试...")
    
    test_dns_resolution()
    print()
    test_connectivity()
    
    print("\n✅ 性能测试完成")

if __name__ == "__main__":
    main()
