import re
import subprocess
from datetime import datetime, timedelta
from typing import List
from models import SecurityEvent


def parse_auth_log(limit: int = 50) -> List[SecurityEvent]:
    """Parse /var/log/auth.log for security events"""
    events = []
    try:
        result = subprocess.run(
            ["tail", "-n", str(limit * 2), "/var/log/auth.log"],
            capture_output=True,
            text=True,
            timeout=5
        )
        for line in result.stdout.split('\n')[-limit:]:
            if not line.strip():
                continue
            
            event = parse_auth_line(line)
            if event:
                events.append(event)
    except (FileNotFoundError, subprocess.TimeoutExpired, PermissionError):
        pass
    
    return list(reversed(events))


def parse_auth_line(line: str) -> SecurityEvent | None:
    """Parse a single line from auth.log"""
    try:
        parts = line.split()
        if len(parts) < 4:
            return None
        
        # Extract timestamp (month day time)
        month_str = parts[0]
        day = int(parts[1])
        time_str = parts[2]
        
        # Create timestamp (assume current year)
        now = datetime.now()
        time_parts = time_str.split(':')
        timestamp = now.replace(
            month=datetime.strptime(month_str, '%b').month,
            day=day,
            hour=int(time_parts[0]),
            minute=int(time_parts[1]),
            second=int(time_parts[2])
        )
        
        source = parts[3]
        message = ' '.join(parts[4:])
        
        # Determine event type and level
        event_type = "auth"
        level = "info"
        user = None
        host = None
        
        if "Failed password" in line:
            level = "warning"
            event_type = "failed_auth"
        elif "Accepted" in line:
            level = "info"
            event_type = "successful_auth"
        elif "Invalid user" in line:
            level = "warning"
            event_type = "invalid_user"
        elif "sudo" in source.lower():
            event_type = "sudo"
            level = "info"
        
        # Extract user and host if available
        if "from" in line:
            from_match = re.search(r'from\s+(\S+)', line)
            if from_match:
                host = from_match.group(1)
        
        user_match = re.search(r'user=(\S+)', line)
        if user_match:
            user = user_match.group(1)
        
        return SecurityEvent(
            timestamp=timestamp,
            event_type=event_type,
            level=level,
            source=source,
            message=message,
            user=user,
            host=host
        )
    except Exception:
        return None


def parse_syslog(limit: int = 50) -> List[SecurityEvent]:
    """Parse syslog for security events"""
    events = []
    try:
        result = subprocess.run(
            ["tail", "-n", str(limit * 2), "/var/log/syslog"],
            capture_output=True,
            text=True,
            timeout=5
        )
        
        for line in result.stdout.split('\n')[-limit:]:
            if not line.strip() or "security" not in line.lower() and "kernel" not in line.lower():
                continue
            
            event = parse_syslog_line(line)
            if event:
                events.append(event)
    except (FileNotFoundError, subprocess.TimeoutExpired, PermissionError):
        pass
    
    return list(reversed(events))


def parse_syslog_line(line: str) -> SecurityEvent | None:
    """Parse a single line from syslog"""
    try:
        parts = line.split()
        if len(parts) < 4:
            return None
        
        month_str = parts[0]
        day = int(parts[1])
        time_str = parts[2]
        
        now = datetime.now()
        time_parts = time_str.split(':')
        timestamp = now.replace(
            month=datetime.strptime(month_str, '%b').month,
            day=day,
            hour=int(time_parts[0]),
            minute=int(time_parts[1]),
            second=int(time_parts[2])
        )
        
        host = parts[3]
        source = parts[4] if len(parts) > 4 else "syslog"
        message = ' '.join(parts[5:]) if len(parts) > 5 else ""
        
        level = "info"
        event_type = "system"
        
        if "error" in message.lower() or "failed" in message.lower():
            level = "warning"
        elif "critical" in message.lower():
            level = "critical"
        
        if "kernel" in source.lower():
            event_type = "kernel"
        
        return SecurityEvent(
            timestamp=timestamp,
            event_type=event_type,
            level=level,
            source=source,
            message=message,
            host=host
        )
    except Exception:
        return None


def get_security_events(limit: int = 50, event_type: str | None = None) -> List[SecurityEvent]:
    """Get security events from various sources"""
    events = []
    
    events.extend(parse_auth_log(limit))
    events.extend(parse_syslog(limit))
    
    # Filter by event type if specified
    if event_type:
        events = [e for e in events if e.event_type == event_type]
    
    # Sort by timestamp descending (newest first)
    events.sort(key=lambda x: x.timestamp, reverse=True)
    
    return events[:limit]
