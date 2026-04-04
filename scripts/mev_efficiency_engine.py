#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DevEfficiency 核心引擎

功能：开发效率并行工程引擎
包括：系统配置评估、WBS任务分解、并行工程规划、执行监控优化

版权声明：© 2026 MetaEvo Technologies. 保留所有权利。
"""

import time
import logging
import psutil
import threading
from typing import Dict, List, Optional, Any, Tuple, Set
from dataclasses import dataclass, field
from enum import Enum
from datetime import datetime
import json
from pathlib import Path

logger = logging.getLogger(__name__)


class TaskStatus(Enum):
    """任务状态"""
    PENDING = "pending"      # 等待中
    READY = "ready"          # 准备就绪
    RUNNING = "running"      # 运行中
    COMPLETED = "completed"  # 已完成
    FAILED = "failed"        # 失败
    BLOCKED = "blocked"      # 阻塞


class ResourceType(Enum):
    """资源类型"""
    CPU = "cpu"              # CPU资源
    MEMORY = "memory"        # 内存资源
    DISK_IO = "disk_io"      # 磁盘IO
    NETWORK = "network"      # 网络资源
    CUSTOM = "custom"        # 自定义资源


@dataclass
class SystemConfig:
    """系统配置评估结果"""
    cpu_cores: int                    # 物理核心数
    cpu_logical_processors: int       # 逻辑处理器数
    total_memory_gb: float            # 总内存(GB)
    available_memory_gb: float        # 可用内存(GB)
    total_disk_gb: float              # 总磁盘空间(GB)
    free_disk_gb: float               # 可用磁盘空间(GB)
    max_parallel_routes: int          # 最大并行路线数
    resource_quotas: Dict[str, float] = field(default_factory=dict)  # 资源配额
    bottlenecks: List[str] = field(default_factory=list)             # 瓶颈识别
    recommendations: List[str] = field(default_factory=list)         # 优化建议


@dataclass
class Task:
    """工作任务"""
    task_id: str
    name: str
    description: str
    estimated_hours: float            # 预估工时(小时)
    dependencies: List[str]           # 依赖任务ID列表
    priority: int = 1                 # 优先级 (1-10, 10最高)
    required_resources: Dict[str, float] = field(default_factory=dict)  # 所需资源
    status: TaskStatus = TaskStatus.PENDING
    assigned_route: Optional[str] = None
    start_time: Optional[float] = None
    end_time: Optional[float] = None
    actual_hours: Optional[float] = None
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class WorkRoute:
    """工作路线"""
    route_id: str
    tasks: List[Task]                 # 分配的任务
    resources: Dict[str, float]       # 分配的资源
    start_time: Optional[float] = None
    end_time: Optional[float] = None
    progress: float = 0.0             # 进度百分比
    status: str = "idle"              # idle, running, completed
    issues: List[str] = field(default_factory=list)


@dataclass
class ParallelPlan:
    """并行计划"""
    plan_id: str
    project_name: str
    system_config: SystemConfig
    tasks: List[Task]
    work_routes: List[WorkRoute]
    critical_path: List[str]          # 关键路径任务ID
    estimated_total_hours: float      # 预估总工时
    parallel_total_hours: float       # 并行总工时
    efficiency_improvement: float     # 效率提升百分比
    created_at: float = field(default_factory=time.time)


@dataclass
class ExecutionMonitor:
    """执行监控"""
    monitor_id: str
    plan_id: str
    start_time: float
    route_monitors: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    system_metrics: List[Dict[str, Any]] = field(default_factory=list)
    issues: List[Dict[str, Any]] = field(default_factory=list)
    optimizations: List[Dict[str, Any]] = field(default_factory=list)


class DevEfficiencyEngine:
    """
    开发效率引擎
    
    核心功能：
    1. 系统配置评估 - 评估最大并行路线数N
    2. WBS任务分解 - 工作任务分解为原子任务
    3. 并行工程规划 - 规划N条并行工作路线
    4. 执行监控优化 - 监控执行并动态优化
    """
    
    def __init__(self, config: Optional[Dict] = None):
        """
        初始化开发效率引擎
        
        Args:
            config: 引擎配置
        """
        self.config = {
            'max_cpu_usage': 0.8,           # 最大CPU使用率
            'min_memory_reserve': 0.2,      # 最小内存保留比例
            'prefer_cpu_cores': True,       # 优先使用物理核心
            'dynamic_adjustment': True,     # 动态调整
            'monitoring_interval': 5,       # 监控间隔(秒)
            'auto_optimize': True,          # 自动优化
            'log_level': 'INFO',            # 日志级别
        }
        
        if config:
            self.config.update(config)
        
        # 设置日志
        logging.basicConfig(
            level=getattr(logging, self.config['log_level']),
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        
        logger.info("DevEfficiencyEngine初始化完成")
    
    def assess_system(self) -> SystemConfig:
        """
        评估系统配置，计算最大并行路线数N
        
        Returns:
            系统配置评估结果
        """
        logger.info("开始评估系统配置...")
        
        try:
            # 获取CPU信息
            cpu_info = self._get_cpu_info()
            
            # 获取内存信息
            memory_info = self._get_memory_info()
            
            # 获取磁盘信息
            disk_info = self._get_disk_info()
            
            # 计算最大并行路线数N
            max_parallel_routes = self._calculate_max_parallel_routes(
                cpu_info, memory_info, disk_info
            )
            
            # 计算资源配额
            resource_quotas = self._calculate_resource_quotas(
                max_parallel_routes, cpu_info, memory_info, disk_info
            )
            
            # 识别瓶颈
            bottlenecks = self._identify_bottlenecks(
                cpu_info, memory_info, disk_info
            )
            
            # 生成优化建议
            recommendations = self._generate_recommendations(
                bottlenecks, max_parallel_routes
            )
            
            config = SystemConfig(
                cpu_cores=cpu_info['cores'],
                cpu_logical_processors=cpu_info['logical_processors'],
                total_memory_gb=memory_info['total_gb'],
                available_memory_gb=memory_info['available_gb'],
                total_disk_gb=disk_info['total_gb'],
                free_disk_gb=disk_info['free_gb'],
                max_parallel_routes=max_parallel_routes,
                resource_quotas=resource_quotas,
                bottlenecks=bottlenecks,
                recommendations=recommendations
            )
            
            logger.info(f"系统评估完成: 最大并行路线数 = {max_parallel_routes}")
            logger.info(f"CPU: {cpu_info['cores']}核心/{cpu_info['logical_processors']}线程")
            logger.info(f"内存: {memory_info['total_gb']:.1f}GB (可用: {memory_info['available_gb']:.1f}GB)")
            logger.info(f"磁盘: {disk_info['total_gb']:.1f}GB (可用: {disk_info['free_gb']:.1f}GB)")
            
            return config
            
        except Exception as e:
            logger.error(f"系统评估失败: {e}")
            # 返回保守估计
            return self._get_conservative_config()
    
    def _get_cpu_info(self) -> Dict[str, Any]:
        """获取CPU信息"""
        try:
            cpu_count = psutil.cpu_count(logical=False) or 1
            logical_count = psutil.cpu_count(logical=True) or cpu_count
            
            # 获取CPU频率
            cpu_freq = psutil.cpu_freq()
            current_freq = cpu_freq.current if cpu_freq else 0
            
            return {
                'cores': cpu_count,
                'logical_processors': logical_count,
                'current_freq_mhz': current_freq,
                'usage_percent': psutil.cpu_percent(interval=0.1)
            }
        except Exception as e:
            logger.warning(f"获取CPU信息失败: {e}")
            return {'cores': 4, 'logical_processors': 8, 'current_freq_mhz': 0, 'usage_percent': 0}
    
    def _get_memory_info(self) -> Dict[str, Any]:
        """获取内存信息"""
        try:
            memory = psutil.virtual_memory()
            total_gb = memory.total / (1024**3)
            available_gb = memory.available / (1024**3)
            
            return {
                'total_gb': total_gb,
                'available_gb': available_gb,
                'percent': memory.percent,
                'used_gb': memory.used / (1024**3)
            }
        except Exception as e:
            logger.warning(f"获取内存信息失败: {e}")
            return {'total_gb': 16.0, 'available_gb': 8.0, 'percent': 50, 'used_gb': 8.0}
    
    def _get_disk_info(self) -> Dict[str, Any]:
        """获取磁盘信息"""
        try:
            # 获取系统盘信息
            disk = psutil.disk_usage('/')
            if not disk:
                # Windows系统
                disk = psutil.disk_usage('C:\\')
            
            total_gb = disk.total / (1024**3)
            free_gb = disk.free / (1024**3)
            
            return {
                'total_gb': total_gb,
                'free_gb': free_gb,
                'percent': disk.percent,
                'used_gb': disk.used / (1024**3)
            }
        except Exception as e:
            logger.warning(f"获取磁盘信息失败: {e}")
            return {'total_gb': 500.0, 'free_gb': 250.0, 'percent': 50, 'used_gb': 250.0}
    
    def _calculate_max_parallel_routes(self, cpu_info: Dict, memory_info: Dict, disk_info: Dict) -> int:
        """计算最大并行路线数N"""
        # 基于CPU核心数计算
        if self.config['prefer_cpu_cores']:
            cpu_based = cpu_info['cores']
        else:
            cpu_based = cpu_info['logical_processors']
        
        # 考虑CPU使用率限制
        cpu_usage = cpu_info['usage_percent'] / 100.0
        available_cpu = max(1, int(cpu_based * (1 - cpu_usage) * self.config['max_cpu_usage']))
        
        # 基于内存计算
        # 假设每条路线需要至少1GB内存
        memory_per_route_gb = 1.0
        memory_based = int(memory_info['available_gb'] * (1 - self.config['min_memory_reserve']) / memory_per_route_gb)
        
        # 基于磁盘空间计算（次要因素）
        disk_per_route_gb = 0.5
        disk_based = int(disk_info['free_gb'] / disk_per_route_gb)
        
        # 取最小值，确保所有资源都足够
        max_routes = min(available_cpu, memory_based, disk_based)
        
        # 确保至少1条路线
        max_routes = max(1, max_routes)
        
        # 限制最大路线数（避免过度并行）
        max_routes = min(max_routes, 16)  # 最大16条路线
        
        logger.debug(f"并行路线计算: CPU={available_cpu}, 内存={memory_based}, 磁盘={disk_based}, 最终={max_routes}")
        
        return max_routes
    
    def _calculate_resource_quotas(self, max_routes: int, cpu_info: Dict, memory_info: Dict, disk_info: Dict) -> Dict[str, float]:
        """计算资源配额"""
        quotas = {}
        
        # CPU配额
        if self.config['prefer_cpu_cores']:
            total_cpu = cpu_info['cores']
        else:
            total_cpu = cpu_info['logical_processors']
        
        # 考虑当前使用率
        available_cpu = total_cpu * (1 - cpu_info['usage_percent'] / 100.0) * self.config['max_cpu_usage']
        cpu_per_route = available_cpu / max_routes
        quotas['cpu_per_route'] = max(0.1, cpu_per_route)  # 至少0.1个CPU
        
        # 内存配额
        available_memory = memory_info['available_gb'] * (1 - self.config['min_memory_reserve'])
        memory_per_route = available_memory / max_routes
        quotas['memory_per_route_gb'] = max(0.5, memory_per_route)  # 至少0.5GB
        
        # 磁盘配额
        disk_per_route = disk_info['free_gb'] / (max_routes * 2)  # 保留一半空间
        quotas['disk_per_route_gb'] = max(0.1, disk_per_route)  # 至少0.1GB
        
        return quotas
    
    def _identify_bottlenecks(self, cpu_info: Dict, memory_info: Dict, disk_info: Dict) -> List[str]:
        """识别系统瓶颈"""
        bottlenecks = []
        
        # CPU瓶颈
        if cpu_info['usage_percent'] > 80:
            bottlenecks.append("CPU使用率过高")
        
        # 内存瓶颈
        if memory_info['percent'] > 80:
            bottlenecks.append("内存使用率过高")
        
        # 磁盘瓶颈
        if disk_info['percent'] > 90:
            bottlenecks.append("磁盘空间不足")
        
        # 核心数较少
        if cpu_info['cores'] < 4:
            bottlenecks.append("CPU核心数较少")
        
        # 内存较少
        if memory_info['total_gb'] < 8:
            bottlenecks.append("内存容量较小")
        
        return bottlenecks
    
    def _generate_recommendations(self, bottlenecks: List[str], max_routes: int) -> List[str]:
        """生成优化建议"""
        recommendations = []
        
        if "CPU使用率过高" in bottlenecks:
            recommendations.append("关闭不必要的程序，释放CPU资源")
        
        if "内存使用率过高" in bottlenecks:
            recommendations.append("关闭内存占用大的程序")
        
        if "磁盘空间不足" in bottlenecks:
            recommendations.append("清理磁盘空间")
        
        if "CPU核心数较少" in bottlenecks:
            recommendations.append("考虑升级CPU或使用更高效的算法")
        
        if "内存容量较小" in bottlenecks:
            recommendations.append("考虑增加内存容量")
        
        # 通用建议
        if max_routes < 4:
            recommendations.append("系统并行能力有限，建议优化任务依赖关系")
        
        recommendations.append(f"建议最大并行路线数: {max_routes}")
        
        return recommendations
    
    def _get_conservative_config(self) -> SystemConfig:
        """获取保守配置（评估失败时使用）"""
        return SystemConfig(
            cpu_cores=4,
            cpu_logical_processors=8,
            total_memory_gb=16.0,
            available_memory_gb=8.0,
            total_disk_gb=500.0,
            free_disk_gb=250.0,
            max_parallel_routes=2,  # 保守估计
            resource_quotas={
                'cpu_per_route': 0.5,
                'memory_per_route_gb': 1.0,
                'disk_per_route_gb': 0.5
            },
            bottlenecks=["系统评估失败，使用保守配置"],
            recommendations=["请检查系统状态，确保psutil库可用"]
        )
    
    def decompose_tasks(self, project: Dict[str, Any]) -> List[Task]:
        """
        WBS工作任务分解
        
        Args:
            project: 项目信息
            
        Returns:
            分解后的任务列表
        """
        logger.info(f"开始WBS任务分解: {project.get('name', '未命名项目')}")
        
        tasks = []
        
        try:
            # 从项目信息中提取任务
            raw_tasks = project.get('tasks', [])
            
            for i, raw_task in enumerate(raw_tasks):
                task_id = raw_task.get('id', f"task_{i+1:03d}")
                
                task = Task(
                    task_id=task_id,
                    name=raw_task.get('name', f"任务{i+1}"),
                    description=raw_task.get('description', ''),
                    estimated_hours=raw_task.get('estimated_hours', 1.0),
                    dependencies=raw_task.get('dependencies', []),
                    priority=raw_task.get('priority', 1),
                    required_resources=raw_task.get('required_resources', {}),
                    metadata=raw_task.get('metadata', {})
                )
                
                tasks.append(task)
            
            # 验证任务依赖关系
            self._validate_task_dependencies(tasks)
            
            logger.info(f"任务分解完成: 共{len(tasks)}个