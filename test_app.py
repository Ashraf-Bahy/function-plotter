import pytest
from PySide2.QtCore import Qt
from main import MainWindow

@pytest.fixture
def app(qtbot):
    """Fixture to initialize the application."""
    window = MainWindow()
    qtbot.addWidget(window)
    return window

def test_valid_input_plotting(app, qtbot):
    """
    E2E Test: Enter valid functions and click plot.
    Ensure no errors and canvas updates.
    """
    # Simulate user typing
    qtbot.keyClicks(app.input1, "x^2")
    qtbot.keyClicks(app.input2, "x + 2")

    # Click the plot button using standard Qt constant
    qtbot.mouseClick(app.plot_btn, Qt.LeftButton)
    
    # Check if canvas has figure
    assert app.canvas.figure.axes, "Plot should be generated"

def test_empty_input_validation(app, qtbot, monkeypatch):
    """
    Test that clicking plot with empty fields triggers an error message.
    """
    # Mock the show_error method to prevent the popup window
    message_box_shown = False
    def mock_show_error(self, message):
        nonlocal message_box_shown
        message_box_shown = True
        assert message == "Please enter both functions."

    monkeypatch.setattr(MainWindow, "show_error", mock_show_error)

    # Click button without typing anything
    qtbot.mouseClick(app.plot_btn, Qt.LeftButton)
    
    assert message_box_shown, "Error message should have been displayed"

def test_invalid_syntax_validation(app, qtbot, monkeypatch):
    """
    Test that garbage input triggers the specific syntax error handler.
    """
    # Mock error display
    error_message = ""
    def mock_show_error(self, message):
        nonlocal error_message
        error_message = message

    monkeypatch.setattr(MainWindow, "show_error", mock_show_error)

    # Enter invalid syntax
    qtbot.keyClicks(app.input1, "5 * x ** ++") # Bad syntax
    qtbot.keyClicks(app.input2, "x")

    qtbot.mouseClick(app.plot_btn, Qt.LeftButton)

    # Verify the error message contains 'syntax'
    assert "syntax" in error_message.lower() or "invalid" in error_message.lower()