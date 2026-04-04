#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DevEfficiency 基础使用示例

展示如何使用 DevEfficiency 进行效率分析和并行规�?"""

import sys
import os
import logging

# 添加父目录到路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scripts.mev_efficiency_core import DevEfficiencyCore

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)


def example_meta_evo_project():
    """MetaEvo项目效率分析示例"""
    print("=" * 60)
    print("DevEfficiency 基础使用示例 - MetaEvo项目")
    print("=" * 60)
    
    # 创建效率引擎
    engine = DevEfficiencyCore()
    
    # 定义MetaEvo项目
    project = {
        'name': 'MetaEvo品牌开发项�?,
        'description': 'MetaEvo品牌标志设计和技术开�?,
        'tasks': [
            {
                'id': 'task_001',
                'name': '品牌标志概念设计',
                'description': '设计8点循环标志概�?,
                'estimated_hours': 4.0,
                'dependencies': [],
                'priority': 10
            },
            {
                'id': 'task_002',
                'name': '色彩系统设计',
                'description': '设计科技蓝到进化绿渐变系�?,
                'estimated_hours': 3.0,
                'dependencies': [],
                'priority': 9
            },
            {
                'id': 'task_003',
                'name': '字体系统设计',
                'description': '设计Inter字体搭配系统',
                'estimated_hours': 2.0,
                'dependencies': [],
                'priority': 8
            },
            {
                'id': 'task_004',
                'name': '权限管理系统开�?,
                'description': '开发权限管理和安全检查系�?,
                'estimated_hours': 6.0,
                'dependencies': [],
                'priority': 10
            },
            {
                'id': 'task_005',
                'name': '数据保护系统开�?,
                'description': '开发数据加密和备份系统',
                'estimated_hours': 5.0,
                'dependencies': ['task_004'],
                'priority': 9
            },
            {
                'id': 'task_006',
                'name': '错误处理系统开�?,
                'description': '开发异常处理和恢复系统',
                'estimated_hours': 4.0,
                'dependencies': ['task_004'],
                'priority': 8
            },
            {
                'id': 'task_007',
                'name': '测试框架建立',
                'description': '建立单元测试和集成测试框�?,
                'estimated_hours': 3.0,
                'dependencies': ['task_005', 'task_006'],
                'priority': 7
            },
            {
                'id': 'task_008',
                'name': '文档编写',
                'description': '编写用户文档和开发文�?,
                'estimated_hours': 4.0,
                'dependencies': ['task_001', 'task_002', 'task_003', 'task_007'],
                'priority': 6
            }
        ]
    }
    
    print(f"\n📋 项目: {project['name']}")
    print(f"📝 描述: {project['description']}")
    print(f"📊 任务�? {len(project['tasks'])}")
    
    # 运行效率分析
    print("\n🔍 开始效率分�?..")
    
    # 假设系统支持4条并行路�?    max_routes = 4
    
    result = engine.run_efficiency_analysis(project, max_routes)
    
    if result['success']:
        print("\n�?效率分析完成!")
        print_results(result)
    else:
        print(f"\n�?分析失败: {result.get('error', '未知错误')}")
    
    return result


def example_simple_project():
    """简单项目效率分析示�?""
    print("\n" + "=" * 60)
    print("DevEfficiency 简单项目示�?)
    print("=" * 60)
    
    engine = DevEfficiencyCore()
    
    project = {
        'name': '简单网站开�?,
        'tasks': [
            {'id': 't1', 'name': '需求分�?, 'estimated_hours': 2.0, 'dependencies': []},
            {'id': 't2', 'name': 'UI设计', 'estimated_hours': 4.0, 'dependencies': ['t1']},
            {'id': 't3', 'name': '前端开�?, 'estimated_hours': 6.0, 'dependencies': ['t2']},
            {'id': 't4', 'name': '后端开�?, 'estimated_hours': 8.0, 'dependencies': ['t1']},
            {'id': 't5', 'name': '数据库设�?, 'estimated_hours': 3.0, 'dependencies': ['t1']},
            {'id': 't6', 'name': '测试', 'estimated_hours': 4.0, 'dependencies': ['t3', 't4', 't5']},
            {'id': 't7', 'name': '部署', 'estimated_hours': 2.0, 'dependencies': ['t6']},
        ]
    }
    
    print(f"\n📋 项目: {project['name']}")
    print(f"📊 任务�? {len(project['tasks'])}")
    
    print("\n🔍 开始效率分�?..")
    result = engine.run_efficiency_analysis(project, max_routes=3)
    
    if result['success']:
        print("\n�?效率分析完成!")
        print_results(result)
    else:
        print(f"\n�?分析失败: {result.get('error', '未知错误')}")
    
    return result


def print_results(result: dict):
    """打印分析结果"""
    analysis = result['efficiency_analysis']
    
    print("\n📈 效率分析结果:")
    print(f"   预估串行时间: {analysis['estimated_serial_hours']:.1f} 小时")
    print(f"   预估并行时间: {analysis['estimated_parallel_hours']:.1f} 小时")
    print(f"   预估效率提升: {analysis['estimated_efficiency']:.1f}%")
    print(f"   实际并行时间: {analysis['actual_parallel_hours']:.1f} 小时")
    print(f"   实际效率提升: {analysis['actual_efficiency']:.1f}%")
    print(f"   节省时间: {analysis['time_saved_hours']:.1f} 小时")
    
    if analysis['efficiency_improvement_verified']:
        print(f"   �?效率提升验证: 成功")
    else:
        print(f"   ⚠️ 效率提升验证: 未达到预�?)
    
    print(f"\n📊 项目统计:")
    print(f"   任务总数: {result['tasks_count']}")
    print(f"   并行路线�? {result['max_parallel_routes']}")
    
    if 'task_distribution' in result:
        print(f"\n📋 任务分配:")
        for route_info in result['task_distribution']:
            print(f"   路线{route_info['route_id']}: {len(route_info['tasks'])}个任�? "
                  f"总工时{route_info['total_hours']:.1f}小时")
    
    print(f"\n💡 建议:")
    if analysis['actual_efficiency'] > 30:
        print("   �?并行效果显著，建议继续使用并行规�?)
    elif analysis['actual_efficiency'] > 10:
        print("   ⚠️ 并行效果一般，建议优化任务依赖关系")
    else:
        print("   🔧 并行效果有限，建议重新设计任务结�?)


def demonstrate_efficiency_comparison():
    """演示不同并行路线数的效率对比"""
    print("\n" + "=" * 60)
    print("并行路线数效率对比演�?)
    print("=" * 60)
    
    engine = DevEfficiencyCore()
    
    # 使用简单项�?    project = {
        'name': '效率对比测试',
        'tasks': [
            {'id': 't1', 'name': '任务1', 'estimated_hours': 4.0, 'dependencies': []},
            {'id': 't2', 'name': '任务2', 'estimated_hours': 3.0, 'dependencies': []},
            {'id': 't3', 'name': '任务3', 'estimated_hours': 5.0, 'dependencies': []},
            {'id': 't4', 'name': '任务4', 'estimated_hours': 2.0, 'dependencies': ['t1']},
            {'id': 't5', 'name': '任务5', 'estimated_hours': 6.0, 'dependencies': ['t2']},
            {'id': 't6', 'name': '任务6', 'estimated_hours': 3.0, 'dependencies': ['t3']},
        ]
    }
    
    print(f"\n📋 测试项目: {project['name']}")
    print(f"📊 任务�? {len(project['tasks'])}")
    
    print("\n🔬 不同并行路线数效率对�?")
    print("-" * 50)
    print("路线�?| 串行时间 | 并行时间 | 效率提升")
    print("-" * 50)
    
    for routes in [1, 2, 3, 4]:
        result = engine.run_efficiency_analysis(project, routes)
        
        if result['success']:
            analysis = result['efficiency_analysis']
            serial = analysis['estimated_serial_hours']
            parallel = analysis['estimated_parallel_hours']
            efficiency = analysis['estimated_efficiency']
            
            print(f"  {routes}     | {serial:7.1f} | {parallel:7.1f} | {efficiency:6.1f}%")
    
    print("-" * 50)
    print("💡 结论: 增加并行路线数可以提高效率，但受任务依赖限制")


def main():
    """主函�?""
    print("🚀 DevEfficiency 使用示例")
    print("版本: 1.0.0")
    print("创建时间: 2026-04-04")
    print("=" * 60)
    
    try:
        # 示例1: MetaEvo项目
        result1 = example_meta_evo_project()
        
        # 示例2: 简单项�?        result2 = example_simple_project()
        
        # 示例3: 效率对比
        demonstrate_efficiency_comparison()
        
        print("\n" + "=" * 60)
        print("🎉 所有示例执行完�?")
        print("=" * 60)
        
        # 总结
        print("\n📋 总结:")
        print("1. DevEfficiency 可以分析项目任务结构")
        print("2. 基于WBS分解和并行工程规�?)
        print("3. 提供效率提升预估和验�?)
        print("4. 帮助优化工作流程和资源分�?)
        print("5. 作为MetaEvo第二个可推广应用技�?)
        
        return True
        
    except Exception as e:
        logger.error(f"示例执行失败: {e}")
        print(f"\n�?错误: {e}")
        return False


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
