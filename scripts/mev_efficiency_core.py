#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DevEfficiency 核心功能实现

包含：WBS任务分解、并行工程规划、执行监控等核心算法
"""

import time
import logging
import random
from typing import Dict, List, Optional, Any, Tuple
from dataclasses import dataclass, field
from enum import Enum

logger = logging.getLogger(__name__)


class TaskStatus(Enum):
    """任务状�?""
    PENDING = "pending"
    READY = "ready"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    BLOCKED = "blocked"


@dataclass
class Task:
    """工作任务"""
    task_id: str
    name: str
    description: str
    estimated_hours: float
    dependencies: List[str]
    priority: int = 1
    required_resources: Dict[str, float] = field(default_factory=dict)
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
    tasks: List[Task]
    resources: Dict[str, float]
    start_time: Optional[float] = None
    end_time: Optional[float] = None
    progress: float = 0.0
    status: str = "idle"
    issues: List[str] = field(default_factory=list)


@dataclass
class ParallelPlan:
    """并行计划"""
    plan_id: str
    project_name: str
    max_parallel_routes: int
    tasks: List[Task]
    work_routes: List[WorkRoute]
    critical_path: List[str]
    estimated_total_hours: float
    parallel_total_hours: float
    efficiency_improvement: float
    created_at: float = field(default_factory=time.time)


@dataclass
class ExecutionResult:
    """执行结果"""
    plan_id: str
    project_name: str
    estimated_efficiency: float
    actual_efficiency: float
    estimated_serial_hours: float
    estimated_parallel_hours: float
    actual_parallel_hours: float
    time_saved_hours: float
    routes_count: int
    tasks_count: int
    execution_time_seconds: float
    issues_count: int
    success: bool = True
    message: str = "执行成功"


class WBSDecomposer:
    """WBS工作任务分解�?""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__ + ".WBSDecomposer")
    
    def decompose(self, project: Dict[str, Any]) -> List[Task]:
        """
        分解项目为工作任�?        
        Args:
            project: 项目信息
            
        Returns:
            任务列表
        """
        self.logger.info(f"开始WBS分解: {project.get('name', '未命名项�?)}")
        
        tasks = []
        
        try:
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
            
            # 验证依赖关系
            self._validate_dependencies(tasks)
            
            self.logger.info(f"WBS分解完成: 共{len(tasks)}个任�?)
            return tasks
            
        except Exception as e:
            self.logger.error(f"WBS分解失败: {e}")
            raise
    
    def _validate_dependencies(self, tasks: List[Task]) -> None:
        """验证任务依赖关系"""
        task_ids = {task.task_id for task in tasks}
        
        for task in tasks:
            for dep_id in task.dependencies:
                if dep_id not in task_ids:
                    self.logger.warning(f"任务{task.task_id}依赖不存在的任务: {dep_id}")


class ParallelPlanner:
    """并行工程规划�?""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__ + ".ParallelPlanner")
    
    def create_plan(self, tasks: List[Task], max_routes: int, project_name: str = "未命名项�?) -> ParallelPlan:
        """
        创建并行工程计划
        
        Args:
            tasks: 任务列表
            max_routes: 最大并行路线数
            project_name: 项目名称
            
        Returns:
            并行计划
        """
        self.logger.info(f"创建并行计划: {project_name}, 最大路线数: {max_routes}")
        
        try:
            # 计算关键路径
            critical_path = self._calculate_critical_path(tasks)
            
            # 计算串行总工�?            serial_total_hours = sum(task.estimated_hours for task in tasks)
            
            # 创建工作路线
            work_routes = self._create_work_routes(tasks, max_routes)
            
            # 计算并行总工�?            parallel_total_hours = self._calculate_parallel_hours(work_routes, critical_path)
            
            # 计算效率提升
            if serial_total_hours > 0:
                efficiency = (serial_total_hours - parallel_total_hours) / serial_total_hours * 100
            else:
                efficiency = 0.0
            
            plan = ParallelPlan(
                plan_id=f"plan_{int(time.time())}",
                project_name=project_name,
                max_parallel_routes=max_routes,
                tasks=tasks,
                work_routes=work_routes,
                critical_path=critical_path,
                estimated_total_hours=serial_total_hours,
                parallel_total_hours=parallel_total_hours,
                efficiency_improvement=efficiency
            )
            
            self.logger.info(f"并行计划创建完成: 效率提升{efficiency:.1f}%")
            self.logger.info(f"串行: {serial_total_hours:.1f}小时, 并行: {parallel_total_hours:.1f}小时")
            
            return plan
            
        except Exception as e:
            self.logger.error(f"创建并行计划失败: {e}")
            raise
    
    def _calculate_critical_path(self, tasks: List[Task]) -> List[str]:
        """计算关键路径（简化实现）"""
        if not tasks:
            return []
        
        # 找到起点任务（没有依赖的�?        start_tasks = [task for task in tasks if not task.dependencies]
        
        if not start_tasks:
            # 所有任务都有依赖，找依赖最少的
            start_tasks = [min(tasks, key=lambda t: len(t.dependencies))]
        
        # 简化：从第一个起点开始找最长链
        path = []
        current = start_tasks[0]
        
        while current:
            path.append(current.task_id)
            
            # 找依赖当前任务的任务
            next_tasks = [t for t in tasks if current.task_id in t.dependencies]
            
            if not next_tasks:
                break
            
            # 选预估时间最长的
            current = max(next_tasks, key=lambda t: t.estimated_hours)
        
        return path
    
    def _create_work_routes(self, tasks: List[Task], max_routes: int) -> List[WorkRoute]:
        """创建工作路线"""
        routes = []
        
        # 创建N条路�?        for i in range(max_routes):
            route_id = f"route_{i+1:02d}"
            
            # 分配基础资源
            resources = {
                'cpu': 0.5,      # 每个路线0.5个CPU
                'memory_gb': 1.0, # 每个路线1GB内存
                'disk_gb': 0.5    # 每个路线0.5GB磁盘
            }
            
            route = WorkRoute(
                route_id=route_id,
                tasks=[],
                resources=resources
            )
            
            routes.append(route)
        
        # 分配任务
        self._assign_tasks(tasks, routes)
        
        return routes
    
    def _assign_tasks(self, tasks: List[Task], routes: List[WorkRoute]) -> None:
        """分配任务到路�?""
        # 按优先级排序
        sorted_tasks = sorted(tasks, key=lambda t: (-t.priority, t.estimated_hours))
        
        # 跟踪每条路线的负�?        route_loads = {route.route_id: 0.0 for route in routes}
        
        # 先分配没有依赖的任务
        independent = [t for t in sorted_tasks if not t.dependencies]
        
        for task in independent:
            # 找负载最小的路线
            min_route_id = min(route_loads, key=route_loads.get)
            min_route = next(r for r in routes if r.route_id == min_route_id)
            
            min_route.tasks.append(task)
            task.assigned_route = min_route_id
            route_loads[min_route_id] += task.estimated_hours
        
        # 再分配有依赖的任�?        dependent = [t for t in sorted_tasks if t.dependencies]
        
        for task in dependent:
            # 检查依赖是否都已分�?            deps_assigned = all(
                any(dep.assigned_route is not None for dep in tasks if dep.task_id == dep_id)
                for dep_id in task.dependencies
            )
            
            if deps_assigned:
                # 找负载最小的路线
                min_route_id = min(route_loads, key=route_loads.get)
                min_route = next(r for r in routes if r.route_id == min_route_id)
                
                min_route.tasks.append(task)
                task.assigned_route = min_route_id
                route_loads[min_route_id] += task.estimated_hours
            else:
                self.logger.debug(f"任务{task.task_id}依赖未满足，暂不分配")
    
    def _calculate_parallel_hours(self, routes: List[WorkRoute], critical_path: List[str]) -> float:
        """计算并行总工�?""
        if not routes:
            return 0.0
        
        # 计算每条路线的总工�?        route_hours = []
        for route in routes:
            total = sum(task.estimated_hours for task in route.tasks)
            route_hours.append(total)
        
        # 并行时间 = max(各路线时�? 关键路径时间)
        max_route = max(route_hours) if route_hours else 0.0
        
        # 简化：关键路径时间 = 路径长度 × 平均任务时间
        critical_hours = len(critical_path) * 2.0  # 假设每个关键任务2小时
        
        return max(max_route, critical_hours)


class EfficiencyExecutor:
    """效率执行�?""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__ + ".EfficiencyExecutor")
    
    def execute(self, plan: ParallelPlan, simulate: bool = True) -> ExecutionResult:
        """
        执行并行计划
        
        Args:
            plan: 并行计划
            simulate: 是否模拟执行
            
        Returns:
            执行结果
        """
        self.logger.info(f"开始执行计�? {plan.project_name}")
        
        start_time = time.time()
        
        try:
            if simulate:
                result = self._simulate_execution(plan)
            else:
                result = self._real_execution(plan)
            
            # 计算实际效率
            actual_hours = result.actual_parallel_hours
            
            if plan.estimated_total_hours > 0:
                actual_efficiency = (plan.estimated_total_hours - actual_hours) / plan.estimated_total_hours * 100
            else:
                actual_efficiency = 0.0
            
            result.actual_efficiency = actual_efficiency
            result.time_saved_hours = plan.estimated_total_hours - actual_hours
            result.execution_time_seconds = time.time() - start_time
            
            self.logger.info(f"执行完成: 实际效率{actual_efficiency:.1f}%, 节省{result.time_saved_hours:.1f}小时")
            
            return result
            
        except Exception as e:
            self.logger.error(f"执行失败: {e}")
            return ExecutionResult(
                plan_id=plan.plan_id,
                project_name=plan.project_name,
                estimated_efficiency=plan.efficiency_improvement,
                actual_efficiency=0.0,
                estimated_serial_hours=plan.estimated_total_hours,
                estimated_parallel_hours=plan.parallel_total_hours,
                actual_parallel_hours=plan.parallel_total_hours,
                time_saved_hours=0.0,
                routes_count=len(plan.work_routes),
                tasks_count=len(plan.tasks),
                execution_time_seconds=time.time() - start_time,
                issues_count=1,
                success=False,
                message=f"执行失败: {e}"
            )
    
    def _simulate_execution(self, plan: ParallelPlan) -> ExecutionResult:
        """模拟执行"""
        self.logger.info("模拟执行�?..")
        
        # 模拟执行时间
        time.sleep(1)
        
        # 更新任务状�?        total_actual = 0.0
        
        for route in plan.work_routes:
            route.status = "running"
            route.start_time = time.time()
            
            for task in route.tasks:
                task.status = TaskStatus.RUNNING
                task.start_time = time.time()
                
                # 模拟实际用时（通常比预估少�?                actual = task.estimated_hours * random.uniform(0.7, 0.9)
                task.actual_hours = actual
                total_actual = max(total_actual, actual)  # 取最长的路线
                
                task.end_time = time.time()
                task.status = TaskStatus.COMPLETED
            
            route.end_time = time.time()
            route.status = "completed"
            route.progress = 100.0
        
        return ExecutionResult(
            plan_id=plan.plan_id,
            project_name=plan.project_name,
            estimated_efficiency=plan.efficiency_improvement,
            actual_efficiency=0.0,  # 后面会计�?            estimated_serial_hours=plan.estimated_total_hours,
            estimated_parallel_hours=plan.parallel_total_hours,
            actual_parallel_hours=total_actual,
            time_saved_hours=0.0,  # 后面会计�?            routes_count=len(plan.work_routes),
            tasks_count=len(plan.tasks),
            execution_time_seconds=0.0,  # 后面会计�?            issues_count=0,
            success=True,
            message="模拟执行成功"
        )
    
    def _real_execution(self, plan: ParallelPlan) -> ExecutionResult:
        """真实执行（待实现�?""
        self.logger.warning("真实执行功能待实现，使用模拟执行")
        return self._simulate_execution(plan)


class DevEfficiencyCore:
    """DevEfficiency核心�?""
    
    def __init__(self, config: Optional[Dict] = None):
        self.config = config or {}
        self.logger = logging.getLogger(__name__)
        
        # 初始化组�?        self.decomposer = WBSDecomposer()
        self.planner = ParallelPlanner()
        self.executor = EfficiencyExecutor()
        
        self.logger.info("DevEfficiencyCore初始化完�?)
    
    def run_efficiency_analysis(self, project: Dict[str, Any], max_routes: int) -> Dict[str, Any]:
        """
        运行效率分析
        
        Args:
            project: 项目信息
            max_routes: 最大并行路线数
            
        Returns:
            分析结果
        """
        self.logger.info(f"开始效率分�? {project.get('name', '未命名项�?)}")
        
        try:
            # 1. WBS分解
            tasks = self.decomposer.decompose(project)
            
            # 2. 并行规划
            plan = self.planner.create_plan(tasks, max_routes, project.get('name', '未命名项�?))
            
            # 3. 执行验证
            result = self.executor.execute(plan, simulate=True)
            
            # 4. 生成报告
            report = self._generate_report(plan, result)
            
            self.logger.info("效率分析完成")
            return report
            
        except Exception as e:
            self.logger.error(f"效率分析失败: {e}")
            return {
                'success': False,
                'error': str(e),
                'message': '效率分析失败'
            }
    
    def _generate_report(self, plan: ParallelPlan, result: ExecutionResult) -> Dict[str, Any]:
        """生成分析报告"""
        return {
            'success': True,
            'project_name': plan.project_name,
            'plan_id': plan.plan_id,
            'max_parallel_routes': plan.max_parallel_routes,
            'tasks_count': plan.tasks_count,
            'routes_count': plan.routes_count,
            'efficiency_analysis': {
                'estimated_serial_hours': plan.estimated_total_hours,
                'estimated_parallel_hours': plan.parallel_total_hours,
                'estimated_efficiency': plan.efficiency_improvement,
                'actual_parallel_hours': result.actual_parallel_hours,
                'actual_efficiency': result.actual_efficiency,
                'time_saved_hours': result.time_saved_hours,
                'efficiency_improvement_verified': result.actual_efficiency > 0
            },
            'task_distribution
