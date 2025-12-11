# 👩‍💻 Stack Trace Detective: Debugging Multithreaded Pipeline Failures

**Time Estimate:** 15-20 minutes  
**Difficulty Level:** Beginner to Intermediate

## 📋 Overview

You're a data engineer at a streaming analytics company, and your Python data pipeline has started failing intermittently during peak processing hours. The pipeline uses `ThreadPoolExecutor` to process multiple data batches concurrently, but you're seeing mysterious hangs and deadlocks that are causing 3 AM alerts. 

Your task is to analyze real stack traces and logs to identify the root cause of these multithreading issues, just like you would in a high-pressure production environment.

By the end of this lab, you'll have hands-on experience with the systematic debugging approach that separates expert-level engineers from those who rely on trial-and-error troubleshooting.

## 🎯 Learning Outcomes

By the end of this lab, you will be able to:

- ✅ Analyze stack traces and logs to identify the root cause of multithreading issues
- ✅ Extract critical information from Python threading stack traces
- ✅ Identify common deadlock and race condition patterns in production logs
- ✅ Create actionable debugging reports for production issues

## 📚 Dataset Information

You'll work with realistic production log files and stack traces from a data pipeline that processes customer transaction data using `ThreadPoolExecutor`. The logs include thread state information, execution timing, and error details that mirror real-world debugging scenarios.

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- Standard library modules (no additional installation required):
  - `threading`
  - `concurrent.futures`
  - `json`
  - `datetime`

### File Structure
```
c24_debug_root/
├── README.md                          # This file
├── stack_trace_debugger.py            # Starter code (YOUR WORKSPACE)
├── reference_solution.py              # Complete solution (check after attempting)
├── data/
│   ├── stack_trace_data.json         # Sample stack trace data
│   └── pipeline_logs.json            # Sample application logs
└── tests/
    └── test_debugger.py              # Unit tests for your functions
```

### Setup Instructions

1. Navigate to the project directory:
   ```bash
   cd c24_debug_root
   ```

2. Run the starter code to see the initial structure:
   ```bash
   python stack_trace_debugger.py
   ```

3. Open `stack_trace_debugger.py` in your editor and start coding!

## 🖥️ Activities

### Activity 1: Stack Trace Pattern Recognition (5-7 minutes)

**Context:** You've received an alert that your data pipeline has hung during batch processing. The monitoring system captured stack traces from all active threads before the system became unresponsive.

**Steps:**
1. Examine the provided stack trace data in `data/stack_trace_data.json`
2. Look for threads waiting on locks or resources
3. Identify which functions were executing when the hang occurred
4. Note the thread IDs and their current states

💡 **Tip:** Look for threads showing "waiting for lock" or "blocked" states - these are your primary suspects for deadlock scenarios.

🤖 **AI Tool Exploration:** Try this comment and see what suggestions you get:
```python
# Analyze this stack trace for potential deadlock patterns
```

#### 🏆 PRACTICE CHALLENGE 1
**TASK:** Parse the stack trace data and identify which threads are involved in the deadlock

**Hint:** Look for circular waiting patterns where Thread A waits for Thread B's lock, and Thread B waits for Thread A's lock

**Expected Outcome:** Your function should return the thread IDs participating in the deadlock

---

### Activity 2: Log Correlation Analysis (5-7 minutes)

**Context:** Beyond the stack trace, you have access to the application logs that show the sequence of events leading up to the failure. You need to correlate log timestamps with thread activities to understand the execution flow.

**Steps:**
1. Parse the log entries to extract thread information and timing
2. Identify when each thread acquired and released locks
3. Track the sequence of database connections and batch processing
4. Look for timing anomalies or unexpected delays

💡 **Tip:** Pay attention to log entries that show lock acquisition without corresponding release events - these indicate where threads got stuck.

#### 🏆 PRACTICE CHALLENGE 2
**TASK:** Create a timeline of thread activities from the log data to show how the deadlock developed

**Hint:** Look for overlapping lock acquisition attempts between threads

**Expected Outcome:** A chronological sequence showing the steps that led to the deadlock condition

---

### Activity 3: Root Cause Documentation (5-6 minutes)

**Context:** Now that you've identified the deadlock pattern, you need to document your findings in a format that can be shared with your team and used to prevent similar issues.

**Steps:**
1. Generate a debugging report that includes:
   - The specific deadlock pattern identified
   - The code locations where the issue occurred
   - Recommended fixes to prevent recurrence
   - Monitoring improvements to catch similar issues earlier

💡 **Tip:** Focus on actionable recommendations - your report should enable other engineers to implement fixes confidently.

#### 🏆 PRACTICE CHALLENGE 3
**TASK:** Implement a deadlock detection function that could be used in production monitoring

**Hint:** Look for circular dependencies in thread waiting states

**Expected Outcome:** A reusable function that can identify potential deadlock conditions in real-time logs

---

## ✅ Success Checklist

- [ ] Successfully identified threads involved in the deadlock from stack trace data
- [ ] Created accurate timeline of events leading to the threading issue
- [ ] Generated actionable debugging report with specific recommendations
- [ ] Implemented working deadlock detection logic
- [ ] All functions execute without errors and return expected results

## 🔍 Common Issues & Solutions

| Problem | Solution |
|---------|----------|
| Stack traces appear confusing or incomplete | Focus on the "waiting for" messages and thread states rather than trying to understand every line |
| Difficulty correlating logs with stack trace timing | Use thread IDs as the primary key to match log entries with stack trace information |
| Deadlock pattern not immediately obvious | Create a visual mapping of which threads are waiting for which resources |

## 🧪 Testing Your Code

Run the test suite to verify your implementation:
```bash
python tests/test_debugger.py
```

## 📖 Additional Resources

- [Python Threading Documentation](https://docs.python.org/3/library/threading.html)
- [Concurrent.futures Documentation](https://docs.python.org/3/library/concurrent.futures.html)
- [Deadlock Detection Algorithms](https://en.wikipedia.org/wiki/Deadlock#Detection)

## 🎓 Summary

### 🔑 Key Points

- Stack traces provide snapshots of thread states that reveal deadlock patterns
- Log correlation is essential for understanding the sequence of events in multithreaded failures
- Systematic analysis of thread interactions prevents time-consuming trial-and-error debugging
- Production debugging requires methodical documentation for team knowledge sharing

### 💻 Reference Solution

Complete working solution provided in `reference_solution.py` - but try to solve it yourself first!

---

**Good luck, and happy debugging! 🐛🔍**
