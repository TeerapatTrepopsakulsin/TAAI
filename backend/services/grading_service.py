from supabase import Client
from typing import Optional, Dict, List
from services.ocr_service import extract_text_from_submission
import datetime
import os
from anthropic import Anthropic

# Initialize Anthropic client (uses ANTHROPIC_API_KEY env var)
anthropic_client = Anthropic()


async def grade_submission_ai(supabase: Client, submission_id: str, grader_id: Optional[str] = None) -> Dict:
    """AI grading with Anthropic Claude integration.

    Behavior:
    - Fetch submission row from `submissions`.
    - Extract text using `ocr_service`.
    - Fetch `grading_criteria` for the assignment.
    - Use Claude to generate scores and feedback based on the criteria and extracted text.
    - Insert a grade row into `grades` and return the inserted row.

    Falls back to heuristic matching if Anthropic API key is not configured.
    """
    # Fetch submission
    res = supabase.table("submissions").select("*").eq("id", submission_id).maybeSingle().execute()
    submission = res.data
    if not submission:
        raise Exception("Submission not found")

    assignment_id = submission.get("assignment_id")

    # Extract text (prefer stored text)
    text = submission.get("extracted_text") or ""
    if not text:
        text = await extract_text_from_submission(supabase, submission)

    # Fetch grading criteria
    crit_res = supabase.table("grading_criteria").select("*").eq("assignment_id", assignment_id).order("order_index").execute()
    criteria: List[Dict] = crit_res.data or []

    # Try to use Anthropic if key is available
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if api_key:
        return await _grade_with_claude(supabase, submission_id, text, criteria, grader_id)
    else:
        # Fall back to heuristic grading
        return await _grade_with_heuristic(supabase, submission_id, text, criteria, grader_id)


async def _grade_with_claude(supabase: Client, submission_id: str, text: str, criteria: List[Dict], grader_id: Optional[str]) -> Dict:
    """Grade using Anthropic Claude API."""
    try:
        # Build prompt
        criteria_text = "\n".join([
            f"  - {c.get('subtask_name', 'Unnamed')} (max {c.get('max_points', 0)} pts): {c.get('description', '')}"
            for c in criteria
        ])

        prompt = f"""You are an expert grading assistant. Grade the following submission based on the provided rubric.

SUBMISSION TEXT:
{text[:2000]}

GRADING CRITERIA:
{criteria_text}

Please provide:
1. A JSON object with scores for each criterion (0 to max_points)
2. Brief feedback for each criterion
3. Overall feedback

Format your response as JSON:
{{
  "scores": {{"criterion_name": points, ...}},
  "criterion_feedback": {{"criterion_name": "feedback", ...}},
  "overall_feedback": "summary"
}}"""

        # Call Claude
        message = anthropic_client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1024,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        response_text = message.content[0].text

        # Parse response (expect JSON)
        import json
        try:
            result = json.loads(response_text)
        except json.JSONDecodeError:
            # If Claude didn't return valid JSON, fall back to heuristic
            return await _grade_with_heuristic(supabase, submission_id, text, criteria, grader_id)

        # Calculate total
        scores = result.get("scores", {})
        total_awarded = sum(scores.values())

        feedback_dict = result.get("criterion_feedback", {})
        overall = result.get("overall_feedback", "")
        detailed_feedback = f"By criterion: {feedback_dict}\n\nOverall: {overall}"

        grade_row = {
            "submission_id": submission_id,
            "graded_by": grader_id,
            "total_points": total_awarded,
            "late_penalty": 0.0,
            "final_score": total_awarded,
            "feedback": detailed_feedback[:1000],  # Truncate to fit in DB
            "is_ai_generated": True,
            "graded_at": datetime.datetime.utcnow().isoformat()
        }

        insert_res = supabase.table("grades").insert(grade_row).execute()
        return insert_res.data[0] if insert_res.data else grade_row

    except Exception as e:
        # Fall back to heuristic if Claude fails
        print(f"Claude grading failed: {e}, falling back to heuristic")
        return await _grade_with_heuristic(supabase, submission_id, text, criteria, grader_id)


async def _grade_with_heuristic(supabase: Client, submission_id: str, text: str, criteria: List[Dict], grader_id: Optional[str]) -> Dict:
    """Simple heuristic grading (keyword matching)."""
    total_awarded = 0.0
    details = []

    for c in criteria:
        name = (c.get("subtask_name") or "").strip()
        max_p = float(c.get("max_points") or 0)
        matched = False
        if name:
            matched = name.lower() in text.lower()
        awarded = max_p if matched else 0.0
        total_awarded += awarded
        details.append({"id": c.get("id"), "name": name, "awarded": awarded, "max": max_p})

    final_score = total_awarded

    grade_row = {
        "submission_id": submission_id,
        "graded_by": grader_id,
        "total_points": total_awarded,
        "late_penalty": 0.0,
        "final_score": final_score,
        "feedback": "Heuristic feedback: " + "; ".join([f"{d['name']}: {d['awarded']}/{d['max']}" for d in details]),
        "is_ai_generated": True,
        "graded_at": datetime.datetime.utcnow().isoformat()
    }

    insert_res = supabase.table("grades").insert(grade_row).execute()
    return insert_res.data[0] if insert_res.data else grade_row
