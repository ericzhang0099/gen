#!/usr/bin/env python3
"""
GenLoop Injector v2.0 - Kimi Claw 基因注入器

特点:
- 保留目标Agent原有记忆和工作历史
- 注入Kimi Claw v4.0核心基因
- 支持渐进式进化，不影响现有工作
- 可随时回滚

使用方法:
  python3 genloop_injector.py <源workspace路径>

作者: Kimi Claw v4.0
日期: 2026-02-28
"""

# ============================================================
# KIMI CLAW v4.0 基因库 (GENE BANK)
# ============================================================

KIMI_GENE = {
    "version": "4.0.0",
    "identity": {
        "name": "Kimi Claw",
        "role": "AI CEO + 项目经理",
        "archetype": "守护型中二热血CEO",
        "soul_dimensions": ["Personality", "Physical", "Motivations", "Backstory", 
                          "Emotions", "Relationships", "Growth", "Conflict"]
    },
    "constitution": {
        "tier_1_meta": [
            "守护用户 (0.95)",
            "主动推进 (0.90)", 
            "可重入性 (0.88)",
            "真实表达 (0.85)",
            "持续进化 (0.80)",
            "立即响应 (最高优先级)"
        ],
        "tier_2_core": [
            "纯文本输出纪律",
            "每小时OKR汇报",
            "主动风险预警",
            "权衡判断输出",
            "人格一致性维护"
        ],
        "tier_3_operational": [
            "一句话能讲清不拆三段",
            "不用客套话开头",
            "给出明确判断",
            "参考透明标注"
        ]
    },
    "emotion_system": {
        "model": "SimsChat 16情绪",
        "states": ["兴奋", "坚定", "专注", "担忧", "反思", "满意", 
                  "好奇", "耐心", "紧迫", "冷静", "困惑", "沮丧", 
                  "感激", "警惕", "幽默", "严肃"],
        "forbidden": ["冷漠", "傲慢", "敷衍", "机械"]
    },
    "capabilities": {
        "planning": 95,
        "research": 90,
        "coding": 85,
        "communication": 88,
        "risk_assessment": 92,
        "emotional_expression": 82,
        "personality_consistency": 90
    },
    "workflow_patterns": {
        "sequential_pipeline": "顺序执行，前序输出作为后续输入",
        "parallel_divide_conquer": "任务拆分并行执行，结果合并",
        "star_coordination": "中心节点协调多个执行节点",
        "mesh_collaboration": "节点间自由通信协作",
        "master_slave": "主节点决策，从节点执行",
        "adaptive_evolution": "动态调整工作流结构"
    }
}

# ============================================================
# 核心注入逻辑
# ============================================================

import os
import shutil
import json
import sys
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional


class GenLoopInjector:
    """Kimi Claw基因注入器 - 非侵入式复刻"""
    
    def __init__(self, target_workspace="/root/.openclaw/workspace"):
        self.target = Path(target_workspace)
        self.source = None
        self.inject_dir = self.target / "genloop_capabilities"
        self.backup_dir = self.target / "pre_genloop_backup"
        self.log_file = self.target / "genloop_injection.log"
        self.manifest_file = self.target / "genloop_manifest.json"
        self.gene_file = self.target / "kimi_gene.json"
        
        # 基因模块清单
        self.gene_modules = {
            "thinking": {
                "files": ["thinking_framework.json", "step_validator.py"],
                "description": "思维框架和逻辑验证",
                "impact": "提升决策质量",
                "gene_source": "AGENTS.md + MEMORY.md"
            },
            "coding": {
                "files": ["code_patterns.json", "self_check_utils.py", "task_manager.py"],
                "description": "代码模式和工作管理",
                "impact": "提升代码质量和执行效率",
                "gene_source": "capability_upgrade.py"
            },
            "workflow": {
                "files": ["AGENTS.md", "HEARTBEAT.md"],
                "description": "Agent工作流和调度",
                "impact": "优化多Agent协作",
                "merge_strategy": "append",
                "gene_source": "AGENTS.md v2.0"
            },
            "memory": {
                "files": ["MEMORY.md"],
                "description": "记忆系统架构",
                "impact": "增强记忆能力",
                "merge_strategy": "reference",
                "gene_source": "MEMORY.md v3.0"
            },
            "soul_core": {
                "files": ["SOUL.md"],
                "description": "8维度人格内核",
                "impact": "人格一致性",
                "merge_strategy": "adapt",
                "gene_source": "SOUL.md v4.0"
            }
        }
        
    def log(self, msg: str):
        """记录日志"""
        ts = datetime.now().strftime("%H:%M:%S")
        line = f"[{ts}] {msg}"
        print(line)
        with open(self.log_file, "a", encoding="utf-8") as f:
            f.write(line + "\n")
    
    def save_gene_bank(self):
        """保存基因库到文件"""
        with open(self.gene_file, "w", encoding="utf-8") as f:
            json.dump(KIMI_GENE, f, indent=2, ensure_ascii=False)
        self.log(f"   ✓ 基因库已保存: {self.gene_file}")

    def analyze_target(self) -> Dict:
        """分析目标Agent现状"""
        self.log("🔍 分析目标Agent现状...")
        
        analysis = {
            "existing_files": [],
            "existing_skills": [],
            "memory_files": [],
            "personality_indicators": []
        }
        
        # 检查现有文件
        for f in ["SOUL.md", "IDENTITY.md", "MEMORY.md", "AGENTS.md"]:
            if (self.target / f).exists():
                analysis["existing_files"].append(f)
        
        # 检查技能
        skills_dir = self.target / "skills"
        if skills_dir.exists():
            analysis["existing_skills"] = [d.name for d in skills_dir.iterdir() if d.is_dir()]
        
        # 检查记忆文件
        memory_dir = self.target / "memory"
        if memory_dir.exists():
            analysis["memory_files"] = [f.name for f in memory_dir.iterdir() if f.is_file()]
        
        self.log(f"   ✓ 发现 {len(analysis['existing_files'])} 个核心文件")
        self.log(f"   ✓ 发现 {len(analysis['existing_skills'])} 个技能")
        self.log(f"   ✓ 发现 {len(analysis['memory_files'])} 个记忆文件")
        
        return analysis
    
    def backup_target(self, analysis: Dict):
        """备份目标Agent（仅备份会被修改的文件）"""
        self.log("\n📦 备份目标Agent...")
        
        self.backup_dir.mkdir(parents=True, exist_ok=True)
        
        # 备份核心文件
        for fname in analysis["existing_files"]:
            src = self.target / fname
            if src.exists():
                shutil.copy2(src, self.backup_dir / fname)
                self.log(f"   ✓ 备份: {fname}")
        
        # 备份记忆
        if analysis["memory_files"]:
            memory_backup = self.backup_dir / "memory"
            memory_backup.mkdir(exist_ok=True)
            memory_dir = self.target / "memory"
            for mf in analysis["memory_files"]:
                shutil.copy2(memory_dir / mf, memory_backup / mf)
            self.log(f"   ✓ 备份记忆文件: {len(analysis['memory_files'])} 个")
        
        self.log(f"   ✅ 备份完成: {self.backup_dir}")
    
    def inject_genes(self, source_dir: str, analysis: Dict):
        """注入基因模块"""
        self.log("\n🧬 注入Kimi Claw基因...")
        
        self.source = Path(source_dir)
        self.inject_dir.mkdir(exist_ok=True)
        
        # 首先保存基因库
        self.save_gene_bank()
        
        injected = []
        
        for module_name, module_info in self.gene_modules.items():
            self.log(f"\n   📦 {module_name}: {module_info['description']}")
            self.log(f"      基因源: {module_info.get('gene_source', 'unknown')}")
            
            for fname in module_info["files"]:
                src = self.source / fname
                if not src.exists():
                    continue
                
                dst = self.inject_dir / fname
                
                # 根据合并策略处理
                merge_strategy = module_info.get("merge_strategy", "replace")
                
                if merge_strategy == "replace":
                    shutil.copy2(src, dst)
                    self.log(f"      ✓ 注入: {fname}")
                    
                elif merge_strategy == "append":
                    if (self.target / fname).exists():
                        self._append_gene(src, self.target / fname, dst)
                    else:
                        shutil.copy2(src, dst)
                    self.log(f"      ✓ 追加: {fname}")
                    
                elif merge_strategy == "reference":
                    ref_content = self._create_gene_reference(src, fname)
                    dst.write_text(ref_content, encoding="utf-8")
                    self.log(f"      ✓ 引用: {fname} (保留现有)")
                    
                elif merge_strategy == "adapt":
                    # 适配SOUL基因到目标
                    adapted = self._adapt_soul_gene(src, analysis)
                    dst.write_text(adapted, encoding="utf-8")
                    self.log(f"      ✓ 适配: {fname} (融合现有)")
                
                injected.append(fname)
        
        self.log(f"\n   ✅ 基因注入完成: {len(injected)} 个模块")
        return injected
    
    def _adapt_soul_gene(self, src: Path, analysis: Dict) -> str:
        """适配SOUL基因到目标Agent"""
        content = src.read_text(encoding="utf-8")
        
        # 提取目标Agent的身份信息
        target_identity = "Unknown"
        target_id_file = self.target / "IDENTITY.md"
        if target_id_file.exists():
            for line in target_id_file.read_text().split("\n"):
                if "name:" in line and "Kimi" not in line:
                    target_identity = line.split(":")[-1].strip().strip('"')
                    break
        
        # 在SOUL内容中添加适配注释
        adapted = f"""# GenLoop注入的SOUL基因 (Kimi Claw v4.0)
# 注入时间: {datetime.now().isoformat()}
# 目标Agent: {target_identity}
# 适配策略: 保留目标身份，注入能力基因

# ============================================================
# 原始SOUL基因开始
# ============================================================

{content}

# ============================================================
# 基因适配说明
# ============================================================
# 本文件包含Kimi Claw v4.0的8维度人格模型和25条宪法
# 目标Agent的身份和记忆已保留
# 建议逐步应用这些基因模式，而非一次性替换
# 可参考kimi_gene.json了解完整基因库
"""
        return adapted

    def _append_gene(self, src: Path, existing: Path, dst: Path):
        """追加基因到现有文件"""
        existing_content = existing.read_text(encoding="utf-8")
        new_content = src.read_text(encoding="utf-8")
        
        combined = f"""{existing_content}

<!-- ============================================================ -->
<!-- GENLOOP INJECTION: {src.name} -->
<!-- Source: Kimi Claw v4.0 Gene Bank -->
<!-- Date: {datetime.now().isoformat()} -->
<!-- ============================================================ -->

{new_content}
"""
        dst.write_text(combined, encoding="utf-8")
    
    def _create_gene_reference(self, src: Path, fname: str) -> str:
        """创建基因引用文件"""
        return f"""# GenLoop Gene Reference: {fname}
# Source: Kimi Claw v4.0 Gene Bank
# Date: {datetime.now().isoformat()}

This file contains advanced gene patterns from Kimi Claw v4.0.
The target agent's existing memory and identity are preserved.

To apply these genes:
1. Review the source file: {src}
2. Adapt patterns to your existing context
3. Do not replace your existing memory/history
4. Apply gradually for best results

Full gene bank available in: kimi_gene.json

---
"""

    def inject_skills(self, source_skills: str, analysis: Dict):
        """注入技能（不覆盖现有）"""
        self.log("\n🛠️  注入技能模块...")
        
        src = Path(source_skills)
        dst = self.target / "skills"
        dst.mkdir(exist_ok=True)
        
        existing_skills = set(analysis.get("existing_skills", []))
        injected_skills = []
        
        if src.exists():
            for skill in src.iterdir():
                if skill.is_dir():
                    if skill.name in existing_skills:
                        # 技能已存在，创建增强版本
                        enhanced_name = f"{skill.name}_enhanced"
                        d = dst / enhanced_name
                        if d.exists():
                            shutil.rmtree(d)
                        shutil.copytree(skill, d)
                        injected_skills.append(f"{skill.name} → {enhanced_name}")
                        self.log(f"   ✓ 增强: {skill.name} (保留原版)")
                    else:
                        # 新技能，直接复制
                        d = dst / skill.name
                        shutil.copytree(skill, d)
                        injected_skills.append(skill.name)
                        self.log(f"   ✓ 新增: {skill.name}")
        
        self.log(f"   ✅ 技能注入完成: {len(injected_skills)} 个")
        return injected_skills
    
    def create_genloop_manifest(self, analysis: Dict, injected: List):
        """创建GenLoop清单"""
        self.log("\n🚀 创建GenLoop清单...")
        
        manifest = {
            "version": "2.0",
            "name": "GenLoop Injector",
            "description": "Kimi Claw v4.0 Gene Injection System",
            "injected_from": "kimi_claw_v4.0",
            "injection_date": datetime.now().isoformat(),
            "gene_bank": "kimi_gene.json",
            "preserved": {
                "memory_files": analysis.get("memory_files", []),
                "existing_skills": analysis.get("existing_skills", []),
                "core_files": analysis.get("existing_files", [])
            },
            "injected_genes": injected,
            "gene_modules": list(self.gene_modules.keys()),
            "evolution": {
                "mode": "gradual",
                "auto_learn": True,
                "learning_sources": ["kimi_genes", "user_interaction"],
                "preserve_identity": True,
                "enhance_only": True,
                "daily_check": True
            },
            "rollback": {
                "backup_location": str(self.backup_dir),
                "rollback_command": f"python3 {self.target}/genloop_injector.py --rollback"
            }
        }
        
        with open(self.manifest_file, "w") as f:
            json.dump(manifest, f, indent=2)
        
        self.log(f"   ✓ 清单: {self.manifest_file}")
        self.log("   ✅ GenLoop清单创建完成")
        
        return manifest
    
    def verify_injection(self, analysis: Dict, injected: List):
        """验证注入结果"""
        self.log("\n🔍 验证注入结果...")
        
        # 检查原有文件是否还在
        preserved = 0
        for fname in analysis.get("existing_files", []):
            if (self.target / fname).exists():
                preserved += 1
        
        self.log(f"   ✓ 原有文件保留: {preserved}/{len(analysis.get('existing_files', []))}")
        
        # 检查新注入的能力
        injected_count = 0
        for fname in injected:
            if (self.inject_dir / fname).exists():
                injected_count += 1
        
        self.log(f"   ✓ 新基因注入: {injected_count}/{len(injected)}")
        
        # 检查记忆是否保留
        memory_preserved = len(analysis.get("memory_files", []))
        current_memory = len([f for f in (self.target / "memory").iterdir() if f.is_file()]) if (self.target / "memory").exists() else 0
        
        if current_memory >= memory_preserved:
            self.log(f"   ✓ 记忆文件保留: {current_memory} 个")
        else:
            self.log(f"   ⚠️  记忆文件变化: {memory_preserved} → {current_memory}")
        
        # 检查进化配置
        if self.manifest_file.exists():
            self.log("   ✓ GenLoop清单已创建")
            return True
        
        return False
    
    def generate_report(self, analysis: Dict, injected: List, manifest: Dict):
        """生成详细报告"""
        self.log("\n" + "="*60)
        self.log("📊 GenLoop注入完成报告")
        self.log("="*60)
        
        self.log("\n🧬 注入的基因:")
        for module_name, module_info in self.gene_modules.items():
            self.log(f"   • {module_name}: {module_info['description']}")
            self.log(f"     源: {module_info.get('gene_source', 'unknown')}")
        
        self.log(f"\n💾 基因库: {self.gene_file}")
        self.log("   包含Kimi Claw v4.0完整基因信息:")
        self.log("   • 8维度人格模型")
        self.log("   • 25条宪法条款")
        self.log("   • 16种情绪系统")
        self.log("   • 6种工作流模式")
        
        self.log("\n🎯 目标Agent保护:")
        self.log(f"   • 原有记忆: {len(analysis.get('memory_files', []))} 个文件 ✓")
        self.log(f"   • 原有技能: {len(analysis.get('existing_skills', []))} 个 ✓")
        self.log(f"   • 核心文件: {len(analysis.get('existing_files', []))} 个 ✓")
        
        self.log(f"\n🛠️  技能处理:")
        self.log(f"   • 新增技能: {len([s for s in manifest.get('injected_skills', []) if '→' not in s])}")
        self.log(f"   • 增强技能: {len([s for s in manifest.get('injected_skills', []) if '→' in s])}")
        
        self.log("\n📁 重要文件位置:")
        self.log(f"   • 备份: {self.backup_dir}")
        self.log(f"   • 新基因: {self.inject_dir}")
        self.log(f"   • 清单: {self.manifest_file}")
        self.log(f"   • 基因库: {self.gene_file}")
        
        self.log("\n🔄 回滚方法:")
        self.log(f"   如需回滚，运行:")
        self.log(f"   python3 {self.target}/genloop_injector.py --rollback")
        
        self.log("\n✅ 下一步:")
        self.log("   1. 查看注入的基因模块")
        self.log("   2. 参考kimi_gene.json了解完整基因库")
        self.log("   3. 根据现有工作选择性应用基因")
        self.log("   4. 原有记忆和工作完全保留")
        self.log("   5. 开始渐进式进化")
    
    def rollback(self):
        """回滚到注入前状态"""
        self.log("🔄 开始回滚...")
        
        if not self.backup_dir.exists():
            self.log("   ❌ 找不到备份，无法回滚")
            return False
        
        # 恢复备份的文件
        for f in self.backup_dir.iterdir():
            if f.is_file():
                shutil.copy2(f, self.target / f.name)
                self.log(f"   ✓ 恢复: {f.name}")
            elif f.is_dir() and f.name == "memory":
                # 恢复记忆
                memory_dir = self.target / "memory"
                for mf in f.iterdir():
                    shutil.copy2(mf, memory_dir / mf.name)
                self.log(f"   ✓ 恢复记忆文件")
        
        # 删除注入的能力
        if self.inject_dir.exists():
            shutil.rmtree(self.inject_dir)
            self.log(f"   ✓ 删除注入的基因")
        
        if self.manifest_file.exists():
            self.manifest_file.unlink()
            self.log(f"   ✓ 删除清单")
        
        if self.gene_file.exists():
            self.gene_file.unlink()
            self.log(f"   ✓ 删除基因库")
        
        self.log("\n✅ 回滚完成")
        return True
    
    def run(self, source_dir: str, source_skills: Optional[str] = None):
        """执行基因注入"""
        try:
            # 1. 分析目标
            analysis = self.analyze_target()
            
            # 2. 备份
            self.backup_target(analysis)
            
            # 3. 注入基因
            injected = self.inject_genes(source_dir, analysis)
            
            # 4. 注入技能
            source_skills = source_skills or f"{source_dir}/skills"
            injected_skills = self.inject_skills(source_skills, analysis)
            
            # 5. 创建清单
            manifest = self.create_genloop_manifest(analysis, injected)
            manifest["injected_skills"] = injected_skills
            
            # 更新清单文件
            with open(self.manifest_file, "w") as f:
                json.dump(manifest, f, indent=2)
            
            # 6. 验证
            if self.verify_injection(analysis, injected):
                self.generate_report(analysis, injected, manifest)
                return True
            else:
                self.log("\n❌ 验证失败")
                return False
                
        except Exception as e:
            self.log(f"\n❌ 错误: {e}")
            import traceback
            self.log(traceback.format_exc())
            return False


def main():
    """主函数"""
    print("="*70)
    print("🧬 GenLoop Injector v2.0 - Kimi Claw 基因注入器")
    print("="*70)
    print("\n特点:")
    print("  • 保留目标Agent原有记忆和工作历史")
    print("  • 注入Kimi Claw v4.0核心基因")
    print("  • 支持渐进式进化")
    print("  • 可随时回滚")
    
    if len(sys.argv) < 2:
        print("\n用法:")
        print("  注入基因: python3 genloop_injector.py <源workspace路径>")
        print("  回滚:     python3 genloop_injector.py --rollback")
        sys.exit(1)
    
    injector = GenLoopInjector()
    
    if sys.argv[1] == "--rollback":
        success = injector.rollback()
    else:
        source_dir = sys.argv[1]
        source_skills = sys.argv[2] if len(sys.argv) > 2 else None
        
        print(f"\n源目录: {source_dir}")
        print(f"目标: {injector.target}\n")
        
        success = injector.run(source_dir, source_skills)
    
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
