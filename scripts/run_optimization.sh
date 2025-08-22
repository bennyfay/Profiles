#!/bin/bash

# 网络代理配置文件一键优化脚本
# 自动运行验证、优化和测试流程

set -e

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 打印带颜色的消息
print_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# 检查Python环境
check_python() {
    if ! command -v python3 &> /dev/null; then
        print_error "Python3 未安装，请先安装Python3"
        exit 1
    fi
    
    # 检查必要的Python包
    python3 -c "import yaml" 2>/dev/null || {
        print_warning "PyYAML 未安装，正在安装..."
        pip3 install PyYAML
    }
}

# 创建必要的目录
create_directories() {
    print_info "创建必要的目录..."
    mkdir -p scripts
    mkdir -p docs
    mkdir -p backup
    mkdir -p optimized
}

# 运行配置验证
run_validation() {
    print_info "运行配置文件验证..."
    if [ -f "scripts/validate_configs.py" ]; then
        python3 scripts/validate_configs.py
        if [ $? -eq 0 ]; then
            print_success "配置验证完成"
        else
            print_warning "配置验证发现问题，请查看验证报告"
        fi
    else
        print_warning "验证脚本不存在，跳过验证步骤"
    fi
}

# 运行配置优化
run_optimization() {
    print_info "运行配置文件优化..."
    if [ -f "scripts/optimize_configs.py" ]; then
        python3 scripts/optimize_configs.py
        if [ $? -eq 0 ]; then
            print_success "配置优化完成"
        else
            print_error "配置优化失败"
            exit 1
        fi
    else
        print_warning "优化脚本不存在，跳过优化步骤"
    fi
}

# 生成性能测试脚本
generate_performance_test() {
    print_info "生成性能测试脚本..."
    cat > scripts/test_performance.py << 'EOF'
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
EOF

    chmod +x scripts/test_performance.py
    print_success "性能测试脚本已生成"
}

# 生成使用说明
generate_usage_guide() {
    print_info "生成使用说明..."
    cat > USAGE_GUIDE.md << 'EOF'
# 网络代理配置文件使用指南

## 🚀 快速开始

### 1. 运行一键优化
```bash
./scripts/run_optimization.sh
```

### 2. 手动运行各个工具

#### 验证配置文件
```bash
python3 scripts/validate_configs.py
```

#### 优化配置文件
```bash
python3 scripts/optimize_configs.py
```

#### 测试性能
```bash
python3 scripts/test_performance.py
```

## 📁 目录结构

```
.
├── Surge/              # Surge配置文件
├── Quantumult/         # Quantumult X配置文件
├── Clash/              # Clash配置文件
├── scripts/            # 工具脚本
├── docs/               # 文档
├── backup/             # 备份文件
├── optimized/          # 优化后的文件
└── README.md           # 项目说明
```

## 🔧 配置说明

### Surge配置
- `Global.conf`: 全局配置文件
- `China.conf`: 中国区域配置文件
- `Ruleset/`: 规则集目录

### Clash配置
- `Global.yaml`: 全局配置文件
- `China.yaml`: 中国区域配置文件
- `RuleSet/`: 规则集目录

### Quantumult X配置
- `Global.conf`: 全局配置文件
- `China.conf`: 中国区域配置文件
- `Filter/`: 过滤器目录
- `Rewrite/`: 重写规则目录

## 📊 性能指标

### 目标性能
- DNS解析时间: < 50ms
- 规则匹配时间: < 10ms
- 内存使用: < 100MB
- CPU使用率: < 5%

### 测试方法
1. 使用内置延迟测试功能
2. 运行性能测试脚本
3. 监控系统资源使用情况

## 🔄 维护建议

### 定期维护
- 每周更新规则集
- 每月检查DNS服务器状态
- 每季度进行性能评估

### 故障排除
1. 检查配置文件语法
2. 验证网络连接
3. 查看错误日志
4. 运行诊断工具

## 📞 技术支持

如果遇到问题，请：
1. 查看验证报告
2. 检查错误日志
3. 运行诊断工具
4. 提交问题报告

## 📚 参考资料

- [Surge官方文档](https://manual.nssurge.com/)
- [Clash Wiki](https://github.com/Dreamacro/clash/wiki)
- [Quantumult X文档](https://github.com/crossutility/Quantumult-X)
EOF

    print_success "使用说明已生成"
}

# 主函数
main() {
    echo "🚀 网络代理配置文件一键优化工具"
    echo "=================================="
    
    # 检查Python环境
    check_python
    
    # 创建目录
    create_directories
    
    # 运行验证
    run_validation
    
    # 运行优化
    run_optimization
    
    # 生成性能测试脚本
    generate_performance_test
    
    # 生成使用说明
    generate_usage_guide
    
    echo ""
    echo "🎉 优化流程完成！"
    echo ""
    echo "📁 文件位置："
    echo "  - 优化后的配置: ./optimized/"
    echo "  - 备份文件: ./backup/"
    echo "  - 验证报告: ./validation_report.md"
    echo "  - 使用说明: ./USAGE_GUIDE.md"
    echo ""
    echo "🔧 下一步操作："
    echo "  1. 查看验证报告了解问题"
    echo "  2. 测试优化后的配置文件"
    echo "  3. 根据实际情况调整配置"
    echo ""
    echo "💡 提示：运行 'python3 scripts/test_performance.py' 进行性能测试"
}

# 运行主函数
main "$@"