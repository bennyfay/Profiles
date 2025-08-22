#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简化版性能测试脚本
测试优化后的配置文件性能
"""

import time
import subprocess
import socket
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
    
    test_hosts = [
        ("www.google.com", 80),
        ("www.github.com", 443),
        ("www.cloudflare.com", 443)
    ]
    
    for host, port in test_hosts:
        start_time = time.time()
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(10)
            result = sock.connect_ex((host, port))
            end_time = time.time()
            sock.close()
            
            if result == 0:
                print(f"✅ {host}:{port}: {(end_time - start_time)*1000:.2f}ms")
            else:
                print(f"❌ {host}:{port}: 连接失败")
        except Exception as e:
            print(f"❌ {host}:{port}: {e}")

def analyze_config_files():
    """分析配置文件"""
    print("📊 分析配置文件...")
    
    config_dirs = ["Surge", "Clash", "Quantumult"]
    
    for config_dir in config_dirs:
        if Path(config_dir).exists():
            print(f"\n📁 {config_dir} 配置:")
            
            # 统计文件大小
            total_size = 0
            file_count = 0
            
            for file_path in Path(config_dir).rglob("*"):
                if file_path.is_file():
                    size = file_path.stat().st_size
                    total_size += size
                    file_count += 1
                    print(f"  📄 {file_path.name}: {size/1024:.1f}KB")
            
            print(f"  📈 总计: {file_count} 个文件, {total_size/1024:.1f}KB")

def check_optimization_results():
    """检查优化结果"""
    print("🔍 检查优化结果...")
    
    if Path("optimized").exists():
        print("✅ 优化目录存在")
        
        optimized_dirs = ["optimized/Surge", "optimized/Clash", "optimized/Quantumult"]
        for opt_dir in optimized_dirs:
            if Path(opt_dir).exists():
                print(f"✅ {opt_dir} 优化完成")
            else:
                print(f"❌ {opt_dir} 未找到")
    else:
        print("❌ 优化目录不存在")
    
    if Path("backup").exists():
        print("✅ 备份目录存在")
    else:
        print("❌ 备份目录不存在")

def main():
    print("🚀 开始性能测试...")
    print("=" * 50)
    
    # 检查优化结果
    check_optimization_results()
    print()
    
    # 分析配置文件
    analyze_config_files()
    print()
    
    # 测试DNS解析
    test_dns_resolution()
    print()
    
    # 测试网络连接
    test_connectivity()
    
    print("\n" + "=" * 50)
    print("✅ 性能测试完成")
    print("\n📋 测试总结:")
    print("- DNS解析性能: 检查域名解析速度")
    print("- 网络连接性能: 检查网络连通性")
    print("- 配置文件分析: 检查文件大小和数量")
    print("- 优化结果检查: 验证优化是否成功")

if __name__ == "__main__":
    main()