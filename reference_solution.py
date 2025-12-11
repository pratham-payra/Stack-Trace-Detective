"""
Stack Trace Detective: Reference Solution
==========================================

This file contains the complete working solution for all lab activities.
Try to solve the challenges yourself before looking at this solution!

Author: Stack Trace Detective Lab
Date: 2024-03-15
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Tuple, Optional
from collections import defaultdict


class StackTraceDebugger:
    """
    A class to analyze stack traces and logs from multithreaded pipeline failures.
    """
    
    def __init__(self, stack_trace_file: str, log_file: str):
        """
        Initialize the debugger with stack trace and log data.
        
        Args:
            stack_trace_file: Path to the JSON file containing stack trace data
            log_file: Path to the JSON file containing application logs
        """
        self.stack_trace_file = stack_trace_file
        self.log_file = log_file
        self.stack_trace_data = None
        self.log_data = None
        
        # Load the data files
        self._load_data()
    
    def _load_data(self):
        """Load stack trace and log data from JSON files."""
        try:
            with open(self.stack_trace_file, 'r') as f:
                self.stack_trace_data = json.load(f)
            
            with open(self.log_file, 'r') as f:
                self.log_data = json.load(f)
            
            print("[SUCCESS] Data files loaded successfully!")
        except FileNotFoundError as e:
            print(f"[ERROR] Could not find data file - {e}")
        except json.JSONDecodeError as e:
            print(f"[ERROR] Invalid JSON format - {e}")
    
    # ========================================================================
    # ACTIVITY 1: Stack Trace Pattern Recognition
    # ========================================================================
    
    def identify_deadlocked_threads(self) -> List[str]:
        """
        Analyze the stack trace data and identify threads involved in a deadlock.
        
        Returns:
            List of thread IDs that are participating in the deadlock
        """
        deadlocked_threads = []
        
        if not self.stack_trace_data:
            return deadlocked_threads
        
        threads = self.stack_trace_data.get('threads', [])
        
        # Create a mapping of which thread is waiting for which lock
        waiting_for_lock = {}  # thread_id -> lock_id
        lock_held_by = {}      # lock_id -> thread_id
        
        # Build the dependency graph
        for thread in threads:
            thread_id = thread['thread_id']
            
            # Record locks held by this thread
            for lock in thread.get('locks_held', []):
                lock_id = lock['lock_id']
                lock_held_by[lock_id] = thread_id
            
            # Record what lock this thread is waiting for
            waiting_for = thread.get('waiting_for')
            if waiting_for and 'lock_id' in waiting_for:
                waiting_for_lock[thread_id] = waiting_for['lock_id']
        
        # Detect circular dependencies (deadlock)
        for thread_id, lock_id in waiting_for_lock.items():
            # Check if the thread holding this lock is also waiting
            holder = lock_held_by.get(lock_id)
            if holder and holder in waiting_for_lock:
                # Check if it creates a cycle back to the original thread
                visited = set()
                current = holder
                
                while current and current not in visited:
                    visited.add(current)
                    
                    # If we've cycled back to the original thread, it's a deadlock
                    if current == thread_id:
                        deadlocked_threads.extend(visited)
                        break
                    
                    # Move to the next thread in the chain
                    next_lock = waiting_for_lock.get(current)
                    if next_lock:
                        current = lock_held_by.get(next_lock)
                    else:
                        break
        
        return list(set(deadlocked_threads))  # Remove duplicates
    
    def get_thread_states(self) -> Dict[str, str]:
        """
        Extract the current state of all threads.
        
        Returns:
            Dictionary mapping thread_id to thread state
        """
        thread_states = {}
        
        if not self.stack_trace_data:
            return thread_states
        
        threads = self.stack_trace_data.get('threads', [])
        
        for thread in threads:
            thread_id = thread['thread_id']
            state = thread.get('state', 'UNKNOWN')
            thread_states[thread_id] = state
        
        return thread_states
    
    def analyze_lock_dependencies(self) -> Dict[str, Dict]:
        """
        Create a mapping of lock dependencies.
        
        Returns:
            Dictionary with lock dependency information
        """
        dependencies = {
            'locks_held': {},      # lock_id -> thread_id
            'locks_wanted': {},    # lock_id -> [thread_ids]
            'thread_locks': {}     # thread_id -> {held: [], waiting: []}
        }
        
        if not self.stack_trace_data:
            return dependencies
        
        threads = self.stack_trace_data.get('threads', [])
        
        for thread in threads:
            thread_id = thread['thread_id']
            
            # Initialize thread locks
            dependencies['thread_locks'][thread_id] = {
                'held': [],
                'waiting': []
            }
            
            # Process held locks
            for lock in thread.get('locks_held', []):
                lock_id = lock['lock_id']
                dependencies['locks_held'][lock_id] = thread_id
                dependencies['thread_locks'][thread_id]['held'].append(lock_id)
            
            # Process waiting locks
            waiting_for = thread.get('waiting_for')
            if waiting_for and 'lock_id' in waiting_for:
                lock_id = waiting_for['lock_id']
                
                if lock_id not in dependencies['locks_wanted']:
                    dependencies['locks_wanted'][lock_id] = []
                
                dependencies['locks_wanted'][lock_id].append(thread_id)
                dependencies['thread_locks'][thread_id]['waiting'].append(lock_id)
        
        return dependencies
    
    # ========================================================================
    # ACTIVITY 2: Log Correlation Analysis
    # ========================================================================
    
    def create_thread_timeline(self) -> List[Dict]:
        """
        Parse the log data and create a chronological timeline of thread activities.
        
        Returns:
            List of timeline events sorted by timestamp
        """
        timeline = []
        
        if not self.log_data:
            return timeline
        
        logs = self.log_data.get('logs', [])
        
        # Filter for lock-related activities
        lock_keywords = ['lock', 'acquire', 'waiting', 'deadlock']
        
        for log in logs:
            # Check if log is related to locks
            message = log.get('message', '').lower()
            context = log.get('context', {})
            
            is_lock_related = any(keyword in message for keyword in lock_keywords)
            is_lock_related = is_lock_related or 'lock_id' in context
            
            if is_lock_related:
                timeline.append({
                    'timestamp': log['timestamp'],
                    'thread_id': log['thread_id'],
                    'level': log['level'],
                    'message': log['message'],
                    'context': context
                })
        
        # Sort by timestamp
        timeline.sort(key=lambda x: x['timestamp'])
        
        return timeline
    
    def find_lock_acquisition_sequence(self) -> Dict[str, List[Dict]]:
        """
        Track the sequence of lock acquisitions for each thread.
        
        Returns:
            Dictionary mapping thread_id to list of lock events
        """
        sequences = defaultdict(list)
        
        if not self.log_data:
            return dict(sequences)
        
        logs = self.log_data.get('logs', [])
        
        for log in logs:
            thread_id = log['thread_id']
            context = log.get('context', {})
            
            # Check if this is a lock-related event
            if 'lock_id' in context and 'action' in context:
                sequences[thread_id].append({
                    'timestamp': log['timestamp'],
                    'lock_id': context['lock_id'],
                    'action': context['action'],
                    'message': log['message']
                })
        
        # Sort each thread's sequence by timestamp
        for thread_id in sequences:
            sequences[thread_id].sort(key=lambda x: x['timestamp'])
        
        return dict(sequences)
    
    def identify_timing_anomalies(self) -> List[Dict]:
        """
        Identify unusual delays or timing issues in the logs.
        
        Returns:
            List of anomalies detected
        """
        anomalies = []
        
        if not self.log_data:
            return anomalies
        
        logs = self.log_data.get('logs', [])
        
        # Define thresholds
        LONG_WAIT_THRESHOLD_MS = 500
        
        for log in logs:
            context = log.get('context', {})
            
            # Check for long wait times
            if 'wait_time_ms' in context:
                wait_time = context['wait_time_ms']
                if wait_time > LONG_WAIT_THRESHOLD_MS:
                    anomalies.append({
                        'type': 'LONG_WAIT',
                        'timestamp': log['timestamp'],
                        'thread_id': log['thread_id'],
                        'wait_time_ms': wait_time,
                        'message': log['message'],
                        'severity': 'HIGH' if wait_time > 1000 else 'MEDIUM'
                    })
            
            # Check for timeout warnings
            if log['level'] in ['WARNING', 'ERROR', 'CRITICAL']:
                if 'timeout' in log['message'].lower() or 'waiting' in log['message'].lower():
                    anomalies.append({
                        'type': 'TIMEOUT_WARNING',
                        'timestamp': log['timestamp'],
                        'thread_id': log['thread_id'],
                        'message': log['message'],
                        'severity': log['level']
                    })
        
        return anomalies
    
    # ========================================================================
    # ACTIVITY 3: Root Cause Documentation
    # ========================================================================
    
    def generate_debugging_report(self) -> str:
        """
        Generate a comprehensive debugging report.
        
        Returns:
            Formatted debugging report as a string
        """
        deadlocked = self.identify_deadlocked_threads()
        thread_states = self.get_thread_states()
        dependencies = self.analyze_lock_dependencies()
        timeline = self.create_thread_timeline()
        anomalies = self.identify_timing_anomalies()
        recommendations = self.recommend_fixes()
        
        report = f"""
=====================================
DEBUGGING REPORT
=====================================
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

1. EXECUTIVE SUMMARY
------------------------------------
System State: {self.stack_trace_data.get('system_state', 'UNKNOWN')}
Deadlock Detected: {self.stack_trace_data.get('deadlock_detected', False)}
Total Threads: {self.stack_trace_data.get('total_threads', 0)}
Deadlocked Threads: {len(deadlocked)}

2. DEADLOCK ANALYSIS
------------------------------------
Deadlock Pattern: {self.stack_trace_data.get('deadlock_pattern', 'Unknown')}
Participating Threads: {', '.join(deadlocked)}

Thread States:
"""
        
        for thread_id, state in thread_states.items():
            report += f"  - {thread_id}: {state}\n"
        
        report += f"""
3. LOCK DEPENDENCY ANALYSIS
------------------------------------
Locks Currently Held:
"""
        
        for lock_id, thread_id in dependencies['locks_held'].items():
            report += f"  - {lock_id} held by {thread_id}\n"
        
        report += "\nLocks Being Waited On:\n"
        
        for lock_id, thread_ids in dependencies['locks_wanted'].items():
            report += f"  - {lock_id} wanted by {', '.join(thread_ids)}\n"
        
        report += f"""
4. TIMELINE OF EVENTS
------------------------------------
Key Events Leading to Deadlock: {len(timeline)} events
"""
        
        if timeline:
            report += f"First Event: {timeline[0]['timestamp']} - {timeline[0]['message']}\n"
            report += f"Last Event: {timeline[-1]['timestamp']} - {timeline[-1]['message']}\n"
        
        report += f"""
5. TIMING ANOMALIES
------------------------------------
Anomalies Detected: {len(anomalies)}
"""
        
        for anomaly in anomalies[:5]:  # Show first 5
            report += f"  - [{anomaly['type']}] {anomaly['thread_id']}: {anomaly['message']}\n"
        
        report += """
6. ROOT CAUSE
------------------------------------
The deadlock occurred due to improper lock ordering in the batch 
processing pipeline. Thread-1 acquired batch_lock and then attempted 
to acquire db_lock, while Thread-2 held db_lock and attempted to 
acquire batch_lock. This created a circular dependency resulting in 
a classic deadlock scenario.

7. RECOMMENDED FIXES
------------------------------------
"""
        
        for i, rec in enumerate(recommendations, 1):
            report += f"{i}. {rec}\n"
        
        report += """
8. MONITORING IMPROVEMENTS
------------------------------------
- Implement real-time deadlock detection using cycle detection
- Add lock acquisition timeout alerts (threshold: 500ms)
- Track lock ordering violations in production
- Set up automated stack trace capture on thread hangs

=====================================
END OF REPORT
=====================================
"""
        
        return report
    
    def detect_deadlock_in_realtime(self, thread_states: Dict) -> Optional[Dict]:
        """
        A reusable function for production monitoring to detect deadlocks.
        
        Args:
            thread_states: Current state of all threads with lock information
                          Format: {thread_id: {'locks_held': [], 'waiting_for': lock_id}}
        
        Returns:
            Dictionary with deadlock information if detected, None otherwise
        """
        # Build dependency graph
        waiting_for = {}  # thread_id -> lock_id
        lock_held_by = {}  # lock_id -> thread_id
        
        for thread_id, state in thread_states.items():
            # Record held locks
            for lock_id in state.get('locks_held', []):
                lock_held_by[lock_id] = thread_id
            
            # Record waiting locks
            if 'waiting_for' in state and state['waiting_for']:
                waiting_for[thread_id] = state['waiting_for']
        
        # Detect cycles using DFS
        def has_cycle(start_thread, visited, rec_stack):
            visited.add(start_thread)
            rec_stack.add(start_thread)
            
            # Get the lock this thread is waiting for
            if start_thread in waiting_for:
                lock_id = waiting_for[start_thread]
                
                # Get the thread holding that lock
                if lock_id in lock_held_by:
                    next_thread = lock_held_by[lock_id]
                    
                    if next_thread not in visited:
                        if has_cycle(next_thread, visited, rec_stack):
                            return True
                    elif next_thread in rec_stack:
                        # Cycle detected!
                        return True
            
            rec_stack.remove(start_thread)
            return False
        
        # Check each thread for cycles
        visited = set()
        for thread_id in thread_states.keys():
            if thread_id not in visited:
                rec_stack = set()
                if has_cycle(thread_id, visited, rec_stack):
                    # Deadlock detected - identify participants
                    deadlock_threads = list(rec_stack)
                    
                    return {
                        'deadlock_detected': True,
                        'participants': deadlock_threads,
                        'timestamp': datetime.now().isoformat(),
                        'pattern': 'circular_wait'
                    }
        
        return None
    
    def recommend_fixes(self) -> List[str]:
        """
        Generate actionable recommendations to prevent similar deadlocks.
        
        Returns:
            List of recommended fixes and improvements
        """
        recommendations = [
            "Implement consistent lock ordering: Always acquire db_lock before batch_lock",
            "Add lock acquisition timeouts (e.g., timeout=5.0) to prevent indefinite blocking",
            "Use context managers (with statements) to ensure locks are always released",
            "Consider using threading.RLock() for reentrant lock scenarios",
            "Implement lock hierarchy documentation in code comments",
            "Add deadlock detection monitoring in production (use detect_deadlock_in_realtime)",
            "Reduce lock scope - hold locks for minimum time necessary",
            "Consider using queue-based communication instead of shared locks where possible",
            "Add comprehensive logging for all lock acquisition/release events",
            "Implement circuit breaker pattern to fail fast on detected deadlocks"
        ]
        
        return recommendations


# ============================================================================
# MAIN EXECUTION
# ============================================================================

def main():
    """
    Main function to run the stack trace debugger.
    """
    print("=" * 70)
    print("Stack Trace Detective: Reference Solution")
    print("=" * 70)
    print()
    
    # Set up file paths
    base_dir = os.path.dirname(os.path.abspath(__file__))
    stack_trace_file = os.path.join(base_dir, 'data', 'stack_trace_data.json')
    log_file = os.path.join(base_dir, 'data', 'pipeline_logs.json')
    
    # Initialize the debugger
    debugger = StackTraceDebugger(stack_trace_file, log_file)
    
    print("\n" + "=" * 70)
    print("ACTIVITY 1: Stack Trace Pattern Recognition")
    print("=" * 70)
    
    # Test Activity 1 functions
    print("\n[ACTIVITY 1.1] Analyzing thread states...")
    thread_states = debugger.get_thread_states()
    for thread_id, state in thread_states.items():
        print(f"  {thread_id}: {state}")
    
    print("\n[ACTIVITY 1.2] Identifying deadlocked threads...")
    deadlocked = debugger.identify_deadlocked_threads()
    print(f"  Deadlocked threads: {deadlocked}")
    
    print("\n[ACTIVITY 1.3] Analyzing lock dependencies...")
    dependencies = debugger.analyze_lock_dependencies()
    print(f"  Locks held: {dependencies['locks_held']}")
    print(f"  Locks wanted: {dependencies['locks_wanted']}")
    
    print("\n" + "=" * 70)
    print("ACTIVITY 2: Log Correlation Analysis")
    print("=" * 70)
    
    # Test Activity 2 functions
    print("\n[ACTIVITY 2.1] Creating thread timeline...")
    timeline = debugger.create_thread_timeline()
    print(f"  Timeline events: {len(timeline)} events")
    if timeline:
        print(f"  First: {timeline[0]['timestamp']} - {timeline[0]['message']}")
        print(f"  Last: {timeline[-1]['timestamp']} - {timeline[-1]['message']}")
    
    print("\n[ACTIVITY 2.2] Finding lock acquisition sequences...")
    sequences = debugger.find_lock_acquisition_sequence()
    for thread_id, events in sequences.items():
        print(f"  {thread_id}: {len(events)} lock events")
    
    print("\n[ACTIVITY 2.3] Identifying timing anomalies...")
    anomalies = debugger.identify_timing_anomalies()
    print(f"  Anomalies detected: {len(anomalies)}")
    for anomaly in anomalies[:3]:
        print(f"    - [{anomaly['type']}] {anomaly['thread_id']}")
    
    print("\n" + "=" * 70)
    print("ACTIVITY 3: Root Cause Documentation")
    print("=" * 70)
    
    # Test Activity 3 functions
    print("\n[ACTIVITY 3.1] Generating debugging report...")
    report = debugger.generate_debugging_report()
    print(report)
    
    print("\n[ACTIVITY 3.2] Testing real-time deadlock detection...")
    # Simulate thread states for testing
    test_states = {
        'Thread-A': {'locks_held': ['lock1'], 'waiting_for': 'lock2'},
        'Thread-B': {'locks_held': ['lock2'], 'waiting_for': 'lock1'}
    }
    result = debugger.detect_deadlock_in_realtime(test_states)
    if result:
        print(f"  [SUCCESS] Deadlock detected: {result['participants']}")
    else:
        print("  [INFO] No deadlock detected")
    
    print("\n" + "=" * 70)
    print("[SUCCESS] Reference Solution Complete!")
    print("=" * 70)


if __name__ == "__main__":
    main()
