"""
Tests for ../app.py

Run from the project directory (not the tests directory) with the invocation `pytest tests/tests.py`
"""
import streamlit as st
from streamlit.testing.v1 import AppTest

def test_button_increments_counter():
    """Test that the counter increments when the button is clicked."""
    at = AppTest.from_file("app.py").run()

    # Initialize the session state.
    # Note that we use at.session_state, not st.session_state. This is the testing session_state object.
    at.session_state.count = 1

    # Click the button
    at.button(key="increment").click().run()

    # Assert that the counter has been incremented
    assert at.session_state.count == 2

def test_button_decrements_counter():
    """Test that the counter decrements when the button is clicked."""
    at = AppTest.from_file("app.py").run()
    
    at.session_state.count = 5
    at.button(key="decrement").click().run()
    
    assert at.session_state.count == 4

def test_button_increments_counter_ten_x():
    """Updated: Test that the increment works in 10x mode using the radio button."""
    at = AppTest.from_file("app.py").run()
    
    # Set radio to 10
    at.radio(key="multiplier").set_value(10).run()
    at.session_state.count = 0
    at.button(key="increment").click().run()
    
    assert at.session_state.count == 10

def test_button_decrements_counter_ten_x():
    """Updated: Test that the decrement works in 10x mode using the radio button."""
    at = AppTest.from_file("app.py").run()
    
    at.radio(key="multiplier").set_value(10).run()
    at.session_state.count = 25
    at.button(key="decrement").click().run()
    
    assert at.session_state.count == 15

def test_decrement_boundary_condition():
    """Updated: Test that the count is not allowed to fall below 0 across modes."""
    at = AppTest.from_file("app.py").run()
    
    # Test boundary at 1x
    at.session_state.count = 0
    at.button(key="decrement").click().run()
    assert at.session_state.count == 0
    
    # Test boundary at 10x
    at.radio(key="multiplier").set_value(10).run()
    at.session_state.count = 5
    at.button(key="decrement").click().run()
    assert at.session_state.count == 0

def test_button_increments_100x():
    """Test that the counter increments by 100 when in 100x mode."""
    at = AppTest.from_file("app.py").run()
    
    # Select the 100 option in the radio button (index 2)
    at.radio(key="multiplier").set_value(100).run()
    at.session_state.count = 0
    
    at.button(key="increment").click().run()
    
    assert at.session_state.count == 100

def test_button_decrements_100x():
    """Test that the counter decrements by 100 when in 100x mode."""
    at = AppTest.from_file("app.py").run()
    
    at.radio(key="multiplier").set_value(100).run()
    at.session_state.count = 250
    
    at.button(key="decrement").click().run()
    
    assert at.session_state.count == 150

def test_decrement_boundary_100x():
    """Test that the count doesn't go below 0 even with a large decrement."""
    at = AppTest.from_file("app.py").run()
    
    at.radio(key="multiplier").set_value(100).run()
    at.session_state.count = 50
    
    at.button(key="decrement").click().run()
    
    assert at.session_state.count == 0

def test_switching_modes_updates_button_labels():
    """Test that the button labels change dynamically based on the mode."""
    at = AppTest.from_file("app.py").run()
    
    # Check 1x labels
    assert at.button(key="increment").label == "plus 1"
    
    # Switch to 100x and check labels
    at.radio(key="multiplier").set_value(100).run()
    assert at.button(key="increment").label == "plus 100"
    assert at.button(key="decrement").label == "minus 100"

def test_output_text_correct():
    """Updated: Test that the text shows the correct value with radio switching."""
    at = AppTest.from_file("app.py").run()
    at.session_state.count = 0

    # 1. Click at 1x
    at.button(key="increment").click().run() 
    # 2. Switch to 10x and click
    at.radio(key="multiplier").set_value(10).run()
    at.button(key="increment").click().run()

    assert at.markdown[0].value == "Total count is 11"