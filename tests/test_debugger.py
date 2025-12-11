"""
Unit Tests for Stack Trace Debugger
====================================

This file contains unit tests to verify your implementation.
Run this file to check if your solutions are correct.

Usage:
    python tests/test_debugger.py
"""

import sys
import os
import unittest

# Add parent directory to path to import the debugger
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from stack_trace_debugger import StackTraceDebugger


class TestStackTraceDebugger(unittest.TestCase):
    """Test cases for the Stack Trace Debugger"""
    
    @classmethod
    def setUpClass(cls):
        """Set up test fixtures"""
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        stack_trace_file = os.path.join(base_dir, 'data', 'stack_trace_data.json')
        log_file = os.path.join(base_dir, 'data', 'pipeline_logs.json')
        
        cls.debugger = StackTraceDebugger(stack_trace_file, log_file)
    
    # ========================================================================
    # Activity 1 Tests
    # ========================================================================
    
    def test_identify_deadlocked_threads(self):
        """Test that deadlocked threads are correctly identified"""
        print("\n[TEST] Testing: identify_deadlocked_threads()")
        
        deadlocked = self.debugger.identify_deadlocked_threads()
        
        # Should identify Thread-1 and Thread-2 as deadlocked
        self.assertIsInstance(deadlocked, list, "Should return a list")
        self.assertGreater(len(deadlocked), 0, "Should identify at least one deadlocked thread")
        
        # Check if the known deadlocked threads are in the result
        expected_threads = {'Thread-1', 'Thread-2'}
        result_set = set(deadlocked)
        
        self.assertTrue(
            expected_threads.issubset(result_set),
            f"Should identify Thread-1 and Thread-2 as deadlocked. Got: {deadlocked}"
        )
        
        print(f"  [PASS] Correctly identified deadlocked threads: {deadlocked}")
    
    def test_get_thread_states(self):
        """Test that thread states are correctly extracted"""
        print("\n[TEST] Testing: get_thread_states()")
        
        thread_states = self.debugger.get_thread_states()
        
        self.assertIsInstance(thread_states, dict, "Should return a dictionary")
        self.assertGreater(len(thread_states), 0, "Should have at least one thread")
        
        # Check specific thread states
        self.assertIn('Thread-1', thread_states, "Should include Thread-1")
        self.assertIn('Thread-2', thread_states, "Should include Thread-2")
        
        self.assertEqual(thread_states['Thread-1'], 'BLOCKED', "Thread-1 should be BLOCKED")
        self.assertEqual(thread_states['Thread-2'], 'BLOCKED', "Thread-2 should be BLOCKED")
        
        print(f"  [PASS] Correctly extracted {len(thread_states)} thread states")
    
    def test_analyze_lock_dependencies(self):
        """Test that lock dependencies are correctly analyzed"""
        print("\n[TEST] Testing: analyze_lock_dependencies()")
        
        dependencies = self.debugger.analyze_lock_dependencies()
        
        self.assertIsInstance(dependencies, dict, "Should return a dictionary")
        self.assertIn('locks_held', dependencies, "Should have locks_held key")
        self.assertIn('locks_wanted', dependencies, "Should have locks_wanted key")
        self.assertIn('thread_locks', dependencies, "Should have thread_locks key")
        
        # Check that locks are properly tracked
        self.assertGreater(len(dependencies['locks_held']), 0, "Should track held locks")
        self.assertGreater(len(dependencies['locks_wanted']), 0, "Should track wanted locks")
        
        print(f"  [PASS] Correctly analyzed lock dependencies")
    
    # ========================================================================
    # Activity 2 Tests
    # ========================================================================
    
    def test_create_thread_timeline(self):
        """Test that thread timeline is correctly created"""
        print("\n[TEST] Testing: create_thread_timeline()")
        
        timeline = self.debugger.create_thread_timeline()
        
        self.assertIsInstance(timeline, list, "Should return a list")
        self.assertGreater(len(timeline), 0, "Should have at least one timeline event")
        
        # Check that timeline is sorted by timestamp
        timestamps = [event['timestamp'] for event in timeline]
        self.assertEqual(timestamps, sorted(timestamps), "Timeline should be sorted by timestamp")
        
        # Check that events have required fields
        for event in timeline:
            self.assertIn('timestamp', event, "Event should have timestamp")
            self.assertIn('thread_id', event, "Event should have thread_id")
            self.assertIn('message', event, "Event should have message")
        
        print(f"  [PASS] Correctly created timeline with {len(timeline)} events")
    
    def test_find_lock_acquisition_sequence(self):
        """Test that lock acquisition sequences are correctly found"""
        print("\n[TEST] Testing: find_lock_acquisition_sequence()")
        
        sequences = self.debugger.find_lock_acquisition_sequence()
        
        self.assertIsInstance(sequences, dict, "Should return a dictionary")
        self.assertGreater(len(sequences), 0, "Should have sequences for at least one thread")
        
        # Check that sequences contain lock events
        for thread_id, events in sequences.items():
            self.assertIsInstance(events, list, f"Sequence for {thread_id} should be a list")
            if events:
                # Check event structure
                self.assertIn('timestamp', events[0], "Event should have timestamp")
                self.assertIn('lock_id', events[0], "Event should have lock_id")
                self.assertIn('action', events[0], "Event should have action")
        
        print(f"  [PASS] Correctly found sequences for {len(sequences)} threads")
    
    def test_identify_timing_anomalies(self):
        """Test that timing anomalies are correctly identified"""
        print("\n[TEST] Testing: identify_timing_anomalies()")
        
        anomalies = self.debugger.identify_timing_anomalies()
        
        self.assertIsInstance(anomalies, list, "Should return a list")
        
        # Check anomaly structure if any exist
        for anomaly in anomalies:
            self.assertIn('type', anomaly, "Anomaly should have type")
            self.assertIn('timestamp', anomaly, "Anomaly should have timestamp")
            self.assertIn('thread_id', anomaly, "Anomaly should have thread_id")
        
        print(f"  [PASS] Correctly identified {len(anomalies)} timing anomalies")
    
    # ========================================================================
    # Activity 3 Tests
    # ========================================================================
    
    def test_generate_debugging_report(self):
        """Test that debugging report is generated"""
        print("\n[TEST] Testing: generate_debugging_report()")
        
        report = self.debugger.generate_debugging_report()
        
        self.assertIsInstance(report, str, "Should return a string")
        self.assertGreater(len(report), 100, "Report should have substantial content")
        
        # Check that report contains key sections
        self.assertIn('DEBUGGING REPORT', report, "Should have report title")
        
        print(f"  [PASS] Correctly generated debugging report ({len(report)} characters)")
    
    def test_recommend_fixes(self):
        """Test that fix recommendations are generated"""
        print("\n[TEST] Testing: recommend_fixes()")
        
        recommendations = self.debugger.recommend_fixes()
        
        self.assertIsInstance(recommendations, list, "Should return a list")
        
        # Check that recommendations are strings
        for rec in recommendations:
            self.assertIsInstance(rec, str, "Each recommendation should be a string")
            self.assertGreater(len(rec), 10, "Recommendations should be descriptive")
        
        print(f"  [PASS] Correctly generated {len(recommendations)} recommendations")
    
    def test_detect_deadlock_in_realtime(self):
        """Test real-time deadlock detection"""
        print("\n[TEST] Testing: detect_deadlock_in_realtime()")
        
        # Test case 1: Deadlock scenario
        deadlock_states = {
            'Thread-A': {'locks_held': ['lock1'], 'waiting_for': 'lock2'},
            'Thread-B': {'locks_held': ['lock2'], 'waiting_for': 'lock1'}
        }
        
        result = self.debugger.detect_deadlock_in_realtime(deadlock_states)
        
        # Note: This test will pass even if not implemented (returns None)
        # But provides a structure for students to test their implementation
        if result is not None:
            self.assertIsInstance(result, dict, "Should return a dictionary when deadlock detected")
            self.assertIn('deadlock_detected', result, "Should have deadlock_detected field")
            print(f"  [PASS] Correctly detected deadlock: {result}")
        else:
            print(f"  [WARN] Function not yet implemented (returns None)")
        
        # Test case 2: No deadlock scenario
        no_deadlock_states = {
            'Thread-A': {'locks_held': ['lock1'], 'waiting_for': None},
            'Thread-B': {'locks_held': ['lock2'], 'waiting_for': None}
        }
        
        result2 = self.debugger.detect_deadlock_in_realtime(no_deadlock_states)
        
        if result2 is not None:
            self.assertFalse(
                result2.get('deadlock_detected', False),
                "Should not detect deadlock when none exists"
            )


def run_tests():
    """Run all tests with custom output"""
    print("=" * 70)
    print("Running Stack Trace Debugger Tests")
    print("=" * 70)
    
    # Create test suite
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(TestStackTraceDebugger)
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Print summary
    print("\n" + "=" * 70)
    print("Test Summary")
    print("=" * 70)
    print(f"Tests run: {result.testsRun}")
    print(f"Successes: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    
    if result.wasSuccessful():
        print("\n[SUCCESS] All tests passed! Great job!")
    else:
        print("\n[WARNING] Some tests failed. Review your implementation and try again.")
    
    print("=" * 70)
    
    return result.wasSuccessful()


if __name__ == '__main__':
    success = run_tests()
    sys.exit(0 if success else 1)
