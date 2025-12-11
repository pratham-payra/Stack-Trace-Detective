# 📁 Project Structure Overview

## Complete File Structure

```
c24_debug_root/
│
├── README.md                          # Main lab instructions and overview
├── QUICKSTART.md                      # Quick 3-step getting started guide
├── VISUAL_GUIDE.md                    # Visual explanation of the deadlock
├── PROJECT_STRUCTURE.md               # This file - project overview
│
├── stack_trace_debugger.py            # ⭐ YOUR WORKSPACE - Implement here!
├── reference_solution.py              # Complete solution (check after trying)
│
├── data/                              # Sample data files
│   ├── stack_trace_data.json         # Stack trace from hung pipeline
│   └── pipeline_logs.json            # Application logs
│
└── tests/                             # Test suite
    └── test_debugger.py              # Unit tests for your implementation
```

## File Descriptions

### 📖 Documentation Files

#### `README.md`
- **Purpose:** Complete lab instructions with all 3 activities
- **Contains:** Learning outcomes, activity steps, tips, success checklist
- **When to read:** Start here to understand the lab objectives

#### `QUICKSTART.md`
- **Purpose:** Fast-track guide to get started in 3 steps
- **Contains:** Setup verification, coding workflow, file overview
- **When to read:** When you want to jump right in

#### `VISUAL_GUIDE.md`
- **Purpose:** Visual explanation of the deadlock scenario
- **Contains:** Timeline diagrams, dependency graphs, prevention strategies
- **When to read:** When you need help understanding the deadlock pattern

#### `PROJECT_STRUCTURE.md`
- **Purpose:** Overview of all files and their relationships
- **Contains:** File structure, descriptions, workflow guide
- **When to read:** When you want to understand the project layout

### 💻 Code Files

#### `stack_trace_debugger.py` ⭐ **YOUR WORKSPACE**
- **Purpose:** Starter code where you implement all functions
- **Contains:** 
  - Class structure with method stubs
  - TODO comments marking where to code
  - Helpful docstrings and hints
  - Main function to test your work
- **What to do:** Implement all functions marked with `# TODO`

#### `reference_solution.py`
- **Purpose:** Complete working solution for all activities
- **Contains:** 
  - Fully implemented functions
  - Detailed comments explaining logic
  - Production-ready code patterns
- **What to do:** Check this AFTER attempting the lab yourself

### 📊 Data Files

#### `data/stack_trace_data.json`
- **Purpose:** Simulated stack trace captured during pipeline hang
- **Contains:**
  - Thread states (BLOCKED, WAITING, RUNNABLE)
  - Lock information (held and wanted)
  - Stack traces for each thread
  - Deadlock metadata
- **Structure:**
  ```json
  {
    "timestamp": "...",
    "system_state": "HUNG",
    "threads": [
      {
        "thread_id": "Thread-1",
        "state": "BLOCKED",
        "locks_held": [...],
        "waiting_for": {...}
      }
    ]
  }
  ```

#### `data/pipeline_logs.json`
- **Purpose:** Application logs showing events leading to deadlock
- **Contains:**
  - Timestamped log entries
  - Thread IDs and log levels
  - Lock acquisition/release events
  - Warning and error messages
- **Structure:**
  ```json
  {
    "logs": [
      {
        "timestamp": "...",
        "level": "INFO",
        "thread_id": "Thread-1",
        "message": "...",
        "context": {...}
      }
    ]
  }
  ```

### 🧪 Test Files

#### `tests/test_debugger.py`
- **Purpose:** Unit tests to verify your implementation
- **Contains:**
  - Test cases for all 3 activities
  - Expected outcomes for each function
  - Helpful error messages
- **How to run:** `python tests/test_debugger.py`
- **Expected output:** Pass/fail status for each function

## Workflow Guide

### Step 1: Understand the Problem
```
Read: README.md → VISUAL_GUIDE.md
Examine: data/stack_trace_data.json, data/pipeline_logs.json
```

### Step 2: Implement Solutions
```
Edit: stack_trace_debugger.py
Focus on: Functions marked with # TODO
Test: Run python stack_trace_debugger.py after each function
```

### Step 3: Verify Your Work
```
Run: python tests/test_debugger.py
Check: All tests should pass
Compare: reference_solution.py (only if stuck)
```

## Activity-to-File Mapping

### Activity 1: Stack Trace Pattern Recognition
**Files to work with:**
- `stack_trace_debugger.py` - Implement functions
- `data/stack_trace_data.json` - Analyze this data
- Focus on: `identify_deadlocked_threads()`, `get_thread_states()`, `analyze_lock_dependencies()`

### Activity 2: Log Correlation Analysis
**Files to work with:**
- `stack_trace_debugger.py` - Implement functions
- `data/pipeline_logs.json` - Parse this data
- Focus on: `create_thread_timeline()`, `find_lock_acquisition_sequence()`, `identify_timing_anomalies()`

### Activity 3: Root Cause Documentation
**Files to work with:**
- `stack_trace_debugger.py` - Implement functions
- Both data files - Synthesize findings
- Focus on: `generate_debugging_report()`, `detect_deadlock_in_realtime()`, `recommend_fixes()`

## Key Concepts by File

### Stack Trace Data Concepts
- Thread states (BLOCKED, WAITING, RUNNABLE)
- Lock ownership and waiting
- Circular dependencies
- Stack frame information

### Log Data Concepts
- Temporal ordering of events
- Lock acquisition sequences
- Timing anomalies
- Error progression

### Code Implementation Concepts
- JSON parsing and data extraction
- Graph cycle detection algorithms
- Timeline construction
- Report generation

## Common Questions

**Q: Which file should I edit?**
A: Only edit `stack_trace_debugger.py`. All other files are reference materials.

**Q: Can I look at the solution?**
A: Try to solve it yourself first! The solution is there for when you're stuck or to compare approaches.

**Q: How do I know if my code is correct?**
A: Run `python tests/test_debugger.py` to verify your implementation.

**Q: What if I don't understand the deadlock?**
A: Read `VISUAL_GUIDE.md` for diagrams and explanations.

**Q: Can I modify the data files?**
A: No need! They're designed to work as-is. Just read and parse them.

## Success Indicators

✅ **You're on track if:**
- Data files load without errors
- Functions return expected data types
- Tests pass for implemented functions
- You understand the deadlock pattern

⚠️ **You might need help if:**
- Can't parse JSON data
- Don't understand circular dependencies
- Tests fail with unexpected errors
- Confused about lock ordering

## Additional Resources

- Python threading docs: https://docs.python.org/3/library/threading.html
- Deadlock detection: https://en.wikipedia.org/wiki/Deadlock
- JSON parsing: https://docs.python.org/3/library/json.html

---

**Ready to start? Open `stack_trace_debugger.py` and begin coding!** 🚀
