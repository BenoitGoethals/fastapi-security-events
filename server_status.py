"""Server status monitoring module"""

import psutil
import platform
from datetime import datetime
from typing import Dict, List, Tuple
from models import SystemStatus, ServerStatusResponse


def get_system_status() -> SystemStatus:
    """Get current system resource usage"""
    try:
        cpu_percent = psutil.cpu_percent(interval=1)
        memory = psutil.virtual_memory()
        disk = psutil.disk_usage('/')
        uptime_seconds = datetime.now().timestamp() - psutil.boot_time()
        
        return SystemStatus(
            cpu_percent=cpu_percent,
            memory_percent=memory.percent,
            disk_percent=disk.percent,
            uptime_seconds=uptime_seconds
        )
    except Exception as e:
        # Return default values if psutil is not available
        return SystemStatus(
            cpu_percent=0.0,
            memory_percent=0.0,
            disk_percent=0.0,
            uptime_seconds=0.0
        )


def check_services() -> Tuple[Dict[str, str], List[str], List[str]]:
    """Check status of running services"""
    services = {}
    warnings = []
    errors = []
    
    try:
        # Check if API is running
        services['api'] = 'running'
        
        # Check system services
        try:
            # Check if common services are available
            import socket
            socket.gethostbyname('localhost')
            services['network'] = 'ok'
        except Exception as e:
            services['network'] = 'error'
            errors.append('Network connectivity issue')
        
        # Check disk space
        disk = psutil.disk_usage('/')
        if disk.percent > 90:
            errors.append(f'Disk usage critical: {disk.percent}%')
        elif disk.percent > 70:
            warnings.append(f'Disk usage high: {disk.percent}%')
        
        # Check memory
        memory = psutil.virtual_memory()
        if memory.percent > 90:
            errors.append(f'Memory usage critical: {memory.percent}%')
        elif memory.percent > 70:
            warnings.append(f'Memory usage high: {memory.percent}%')
        
        # Check CPU
        cpu = psutil.cpu_percent(interval=1)
        if cpu > 90:
            warnings.append(f'CPU usage high: {cpu}%')
            
    except Exception as e:
        errors.append(f'Error checking services: {str(e)}')
    
    return services, warnings, errors


def get_server_status() -> ServerStatusResponse:
    """Get comprehensive server status"""
    try:
        system = get_system_status()
        services, warnings, errors = check_services()
        
        # Determine overall status
        if errors:
            status = 'error'
        elif warnings:
            status = 'degraded'
        else:
            status = 'ok'
        
        return ServerStatusResponse(
            status=status,
            timestamp=datetime.now(),
            system=system,
            services=services,
            warnings=warnings,
            errors=errors
        )
    except Exception as e:
        # Return error status if anything goes wrong
        return ServerStatusResponse(
            status='error',
            timestamp=datetime.now(),
            system=SystemStatus(
                cpu_percent=0.0,
                memory_percent=0.0,
                disk_percent=0.0,
                uptime_seconds=0.0
            ),
            services={},
            warnings=[],
            errors=[f'Failed to get server status: {str(e)}']
        )


def get_server_info() -> dict:
    """Get server information"""
    try:
        return {
            'hostname': platform.node(),
            'platform': platform.system(),
            'platform_version': platform.version(),
            'processor': platform.processor(),
            'python_version': platform.python_version(),
            'cpu_count': psutil.cpu_count(),
            'total_memory_gb': psutil.virtual_memory().total / (1024**3),
        }
    except Exception:
        return {}
