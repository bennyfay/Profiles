#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
配置文件验证工具
检查Surge、Quantumult X和Clash配置文件的正确性和完整性
"""

import os
import re
import yaml
import json
from pathlib import Path
from typing import List, Dict, Any, Tuple

class ConfigValidator:
    def __init__(self, base_path: str = "."):
        self.base_path = Path(base_path)
        self.errors = []
        self.warnings = []
        
    def validate_surge_config(self, config_file: Path) -> bool:
        """验证Surge配置文件"""
        if not config_file.exists():
            self.errors.append(f"配置文件不存在: {config_file}")
            return False
            
        try:
            content = config_file.read_text(encoding='utf-8')
            
            # 检查必要的部分
            required_sections = ['[General]', '[Proxy]', '[Proxy Group]', '[Rule]']
            for section in required_sections:
                if section not in content:
                    self.errors.append(f"缺少必要部分: {section}")
            
            # 检查DNS配置
            if 'dns-server' not in content:
                self.warnings.append("建议添加DNS服务器配置")
            
            # 检查代理配置
            proxy_pattern = r'\[Proxy\](.*?)(?=\[|$)'
            proxy_match = re.search(proxy_pattern, content, re.DOTALL)
            if not proxy_match:
                self.errors.append("缺少代理配置")
            
            # 检查规则配置
            rule_pattern = r'\[Rule\](.*?)(?=\[|$)'
            rule_match = re.search(rule_pattern, content, re.DOTALL)
            if not rule_match:
                self.errors.append("缺少规则配置")
            
            return len(self.errors) == 0
            
        except Exception as e:
            self.errors.append(f"解析配置文件失败: {e}")
            return False
    
    def validate_clash_config(self, config_file: Path) -> bool:
        """验证Clash配置文件"""
        if not config_file.exists():
            self.errors.append(f"配置文件不存在: {config_file}")
            return False
            
        try:
            with open(config_file, 'r', encoding='utf-8') as f:
                config = yaml.safe_load(f)
            
            # 检查必要的配置项
            required_keys = ['port', 'mode', 'proxies', 'proxy-groups', 'rules']
            for key in required_keys:
                if key not in config:
                    self.errors.append(f"缺少必要配置项: {key}")
            
            # 检查端口配置
            if 'port' in config and not isinstance(config['port'], int):
                self.errors.append("端口配置必须是数字")
            
            # 检查模式配置
            valid_modes = ['rule', 'global', 'direct']
            if 'mode' in config and config['mode'] not in valid_modes:
                self.errors.append(f"无效的模式配置: {config['mode']}")
            
            # 检查代理配置
            if 'proxies' in config and not isinstance(config['proxies'], list):
                self.errors.append("代理配置必须是列表")
            
            # 检查规则配置
            if 'rules' in config and not isinstance(config['rules'], list):
                self.errors.append("规则配置必须是列表")
            
            return len(self.errors) == 0
            
        except yaml.YAMLError as e:
            self.errors.append(f"YAML格式错误: {e}")
            return False
        except Exception as e:
            self.errors.append(f"解析配置文件失败: {e}")
            return False
    
    def validate_quantumult_config(self, config_file: Path) -> bool:
        """验证Quantumult X配置文件"""
        if not config_file.exists():
            self.errors.append(f"配置文件不存在: {config_file}")
            return False
            
        try:
            content = config_file.read_text(encoding='utf-8')
            
            # 检查必要的部分
            required_sections = ['[general]', '[dns]', '[policy]', '[server_local]', '[filter_local]']
            for section in required_sections:
                if section not in content:
                    self.errors.append(f"缺少必要部分: {section}")
            
            # 检查DNS配置
            if 'server=' not in content:
                self.warnings.append("建议添加DNS服务器配置")
            
            # 检查策略配置
            policy_pattern = r'\[policy\](.*?)(?=\[|$)'
            policy_match = re.search(policy_pattern, content, re.DOTALL)
            if not policy_match:
                self.errors.append("缺少策略配置")
            
            # 检查服务器配置
            server_pattern = r'\[server_local\](.*?)(?=\[|$)'
            server_match = re.search(server_pattern, content, re.DOTALL)
            if not server_match:
                self.warnings.append("建议添加本地服务器配置")
            
            return len(self.errors) == 0
            
        except Exception as e:
            self.errors.append(f"解析配置文件失败: {e}")
            return False
    
    def validate_rules(self, rules_dir: Path) -> bool:
        """验证规则文件"""
        if not rules_dir.exists():
            self.warnings.append(f"规则目录不存在: {rules_dir}")
            return True
            
        valid_rules = []
        invalid_rules = []
        
        for rule_file in rules_dir.glob("*.list"):
            try:
                content = rule_file.read_text(encoding='utf-8')
                lines = content.split('\n')
                
                for line_num, line in enumerate(lines, 1):
                    line = line.strip()
                    if line and not line.startswith('#'):
                        # 检查规则格式
                        if not self.is_valid_rule(line):
                            invalid_rules.append(f"{rule_file.name}:{line_num} - {line}")
                        else:
                            valid_rules.append(line)
                            
            except Exception as e:
                self.errors.append(f"读取规则文件失败 {rule_file}: {e}")
        
        if invalid_rules:
            self.warnings.append(f"发现 {len(invalid_rules)} 个可能无效的规则")
            for rule in invalid_rules[:5]:  # 只显示前5个
                self.warnings.append(f"  {rule}")
        
        return len(self.errors) == 0
    
    def is_valid_rule(self, rule: str) -> bool:
        """检查规则格式是否有效"""
        # 基本的规则格式检查
        valid_patterns = [
            r'^DOMAIN,.*,.*$',
            r'^DOMAIN-SUFFIX,.*,.*$',
            r'^DOMAIN-KEYWORD,.*,.*$',
            r'^IP-CIDR,.*,.*$',
            r'^GEOIP,.*,.*$',
            r'^FINAL,.*$',
            r'^MATCH,.*$'
        ]
        
        for pattern in valid_patterns:
            if re.match(pattern, rule):
                return True
        
        return False
    
    def check_duplicate_rules(self, rules_dir: Path) -> List[str]:
        """检查重复规则"""
        duplicates = []
        all_rules = {}
        
        for rule_file in rules_dir.glob("*.list"):
            try:
                content = rule_file.read_text(encoding='utf-8')
                lines = content.split('\n')
                
                for line_num, line in enumerate(lines, 1):
                    line = line.strip()
                    if line and not line.startswith('#'):
                        if line in all_rules:
                            duplicates.append(f"重复规则: {line} (在 {all_rules[line]} 和 {rule_file.name}:{line_num})")
                        else:
                            all_rules[line] = f"{rule_file.name}:{line_num}"
                            
            except Exception as e:
                self.errors.append(f"检查重复规则失败 {rule_file}: {e}")
        
        return duplicates
    
    def generate_validation_report(self) -> str:
        """生成验证报告"""
        report = []
        report.append("# 配置文件验证报告")
        report.append("")
        
        if self.errors:
            report.append("## ❌ 错误")
            for error in self.errors:
                report.append(f"- {error}")
            report.append("")
        
        if self.warnings:
            report.append("## ⚠️ 警告")
            for warning in self.warnings:
                report.append(f"- {warning}")
            report.append("")
        
        if not self.errors and not self.warnings:
            report.append("## ✅ 验证通过")
            report.append("所有配置文件都通过了验证检查。")
        else:
            report.append("## 📋 建议")
            report.append("1. 修复所有错误")
            report.append("2. 处理重要警告")
            report.append("3. 重新运行验证")
        
        return '\n'.join(report)
    
    def run_validation(self) -> bool:
        """运行完整的验证流程"""
        print("🔍 开始配置文件验证...")
        
        # 验证Surge配置
        surge_configs = [
            self.base_path / "Surge" / "Global.conf",
            self.base_path / "Surge" / "China.conf"
        ]
        for config in surge_configs:
            if config.exists():
                print(f"验证Surge配置: {config.name}")
                self.validate_surge_config(config)
        
        # 验证Clash配置
        clash_configs = [
            self.base_path / "Clash" / "Global.yaml",
            self.base_path / "Clash" / "China.yaml"
        ]
        for config in clash_configs:
            if config.exists():
                print(f"验证Clash配置: {config.name}")
                self.validate_clash_config(config)
        
        # 验证Quantumult配置
        quantumult_configs = [
            self.base_path / "Quantumult" / "Global.conf",
            self.base_path / "Quantumult" / "China.conf"
        ]
        for config in quantumult_configs:
            if config.exists():
                print(f"验证Quantumult配置: {config.name}")
                self.validate_quantumult_config(config)
        
        # 验证规则文件
        rules_dirs = [
            self.base_path / "Surge" / "Ruleset",
            self.base_path / "Clash" / "RuleSet"
        ]
        for rules_dir in rules_dirs:
            if rules_dir.exists():
                print(f"验证规则文件: {rules_dir.name}")
                self.validate_rules(rules_dir)
                
                # 检查重复规则
                duplicates = self.check_duplicate_rules(rules_dir)
                if duplicates:
                    self.warnings.extend(duplicates[:10])  # 只显示前10个重复
        
        # 生成报告
        report = self.generate_validation_report()
        report_file = self.base_path / "validation_report.md"
        report_file.write_text(report, encoding='utf-8')
        
        print("✅ 验证完成！")
        print(f"📄 验证报告已保存到: {report_file}")
        
        if self.errors:
            print(f"❌ 发现 {len(self.errors)} 个错误")
        if self.warnings:
            print(f"⚠️ 发现 {len(self.warnings)} 个警告")
        
        return len(self.errors) == 0

def main():
    validator = ConfigValidator()
    success = validator.run_validation()
    
    if success:
        print("🎉 所有配置文件验证通过！")
    else:
        print("❌ 配置文件验证失败，请查看报告并修复问题。")

if __name__ == "__main__":
    main()