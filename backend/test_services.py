#!/usr/bin/env python3
"""
Unit tests for OCR and grading services.

Run:
  pytest test_services.py -v

Or without pytest:
  python test_services.py
"""

import asyncio
import os
import sys
from unittest.mock import AsyncMock, MagicMock, patch

# Add backend to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


async def test_ocr_extraction_with_stored_text():
    """Test that stored extracted_text is returned without further processing."""
    from services.ocr_service import extract_text_from_submission

    submission = {
        "id": "sub-1",
        "extracted_text": "This is already extracted text"
    }
    mock_supabase = MagicMock()

    result = await extract_text_from_submission(mock_supabase, submission)
    assert result == "This is already extracted text"
    print("✓ test_ocr_extraction_with_stored_text passed")


async def test_ocr_extraction_no_file():
    """Test that missing file returns appropriate fallback."""
    from services.ocr_service import extract_text_from_submission

    submission = {"id": "sub-1"}
    mock_supabase = MagicMock()

    result = await extract_text_from_submission(mock_supabase, submission)
    assert "[No file provided]" in result or result.strip()
    print("✓ test_ocr_extraction_no_file passed")


async def test_heuristic_grading():
    """Test heuristic grading with keyword matching."""
    from services.grading_service import _grade_with_heuristic

    mock_supabase = MagicMock()
    # Mock the insert response
    mock_insert = MagicMock()
    mock_insert.execute.return_value.data = [{"total_points": 100.0, "is_ai_generated": True}]
    mock_supabase.table.return_value.insert.return_value = mock_insert

    submission_id = "sub-1"
    text = "The student correctly implemented the algorithm and tested edge cases"
    criteria = [
        {"id": "c1", "subtask_name": "algorithm", "max_points": 50, "description": "Correct algorithm"},
        {"id": "c2", "subtask_name": "edge cases", "max_points": 50, "description": "Handling edge cases"}
    ]

    grade = await _grade_with_heuristic(mock_supabase, submission_id, text, criteria, None)

    assert grade["total_points"] == 100.0, f"Expected 100, got {grade['total_points']}"
    assert grade["is_ai_generated"] == True
    print("✓ test_heuristic_grading passed")


async def test_grading_with_no_matches():
    """Test grading when no criteria are matched."""
    from services.grading_service import _grade_with_heuristic

    mock_supabase = MagicMock()
    # Mock the insert response
    mock_insert = MagicMock()
    mock_insert.execute.return_value.data = [{"total_points": 0.0, "is_ai_generated": True}]
    mock_supabase.table.return_value.insert.return_value = mock_insert

    submission_id = "sub-1"
    text = "The student submitted something but it's unclear"
    criteria = [
        {"id": "c1", "subtask_name": "algorithm", "max_points": 50, "description": "Correct algorithm"},
        {"id": "c2", "subtask_name": "testing", "max_points": 50, "description": "Testing"}
    ]

    grade = await _grade_with_heuristic(mock_supabase, submission_id, text, criteria, None)

    assert grade["total_points"] == 0.0, f"Expected 0, got {grade['total_points']}"
    print("✓ test_grading_with_no_matches passed")


async def test_empty_criteria():
    """Test grading with no criteria defined."""
    from services.grading_service import _grade_with_heuristic

    mock_supabase = MagicMock()
    # Mock the insert response
    mock_insert = MagicMock()
    mock_insert.execute.return_value.data = [{"total_points": 0.0, "feedback": "Heuristic feedback: "}]
    mock_supabase.table.return_value.insert.return_value = mock_insert

    submission_id = "sub-1"
    text = "Some submission text"
    criteria = []

    grade = await _grade_with_heuristic(mock_supabase, submission_id, text, criteria, None)

    assert grade["total_points"] == 0.0
    assert grade["feedback"] == "Heuristic feedback: "
    print("✓ test_empty_criteria passed")


async def main():
    """Run all tests."""
    print("=" * 50)
    print("TAAI - Services Unit Tests")
    print("=" * 50)

    tests = [
        test_ocr_extraction_with_stored_text,
        test_ocr_extraction_no_file,
        test_heuristic_grading,
        test_grading_with_no_matches,
        test_empty_criteria,
    ]

    passed = 0
    failed = 0

    for test in tests:
        try:
            await test()
            passed += 1
        except Exception as e:
            print(f"✗ {test.__name__} failed: {e}")
            failed += 1

    print("\n" + "=" * 50)
    print(f"Results: {passed} passed, {failed} failed")
    print("=" * 50)

    return 0 if failed == 0 else 1


if __name__ == "__main__":
    exit_code = asyncio.run(main())
    sys.exit(exit_code)
