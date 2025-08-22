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
