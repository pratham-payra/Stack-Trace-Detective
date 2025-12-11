# 🚀 Quick Start Guide

## Get Started in 3 Steps

### Step 1: Verify Setup
```bash
cd c24_debug_root
python stack_trace_debugger.py
```

You should see the program load successfully and display empty/placeholder results.

### Step 2: Start Coding
Open `stack_trace_debugger.py` and implement the functions marked with `# TODO: Implement this function`

**Start with Activity 1:**
- `identify_deadlocked_threads()` - Find threads in circular wait
- `get_thread_states()` - Extract thread states from data
- `analyze_lock_dependencies()` - Map lock relationships

### Step 3: Test Your Work
```bash
python tests/test_debugger.py
```

Run tests after implementing each function to verify correctness.

## 📁 File Overview

| File | Purpose |
|------|---------|
| `stack_trace_debugger.py` | **YOUR WORKSPACE** - Implement functions here |
| `reference_solution.py` | Complete solution (check after attempting) |
| `data/stack_trace_data.json` | Sample stack trace from hung pipeline |
| `data/pipeline_logs.json` | Application logs leading to failure |
| `tests/test_debugger.py` | Unit tests to verify your implementation |

## 💡 Tips for Success

1. **Read the data files first** - Understand the structure before coding
2. **Implement incrementally** - Complete one function, test it, then move on
3. **Use print statements** - Debug your logic as you go
4. **Check the solution only after trying** - Learning happens through struggle!

## 🎯 Expected Timeline

- Activity 1: 5-7 minutes
- Activity 2: 5-7 minutes  
- Activity 3: 5-6 minutes
- **Total: 15-20 minutes**

## ❓ Need Help?

- Review the sample data in `data/` folder
- Check function docstrings for hints
- Run tests frequently to catch errors early
- Compare your output with expected behavior in tests

**Good luck! 🍀**
