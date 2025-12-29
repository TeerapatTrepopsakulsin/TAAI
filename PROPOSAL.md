# Proposal: TAAI
## Description:

TAAI is a smart educational assistant designed to seamlessly integrate with Google Classroom to automate and assist in grading student homework and assignments. Leveraging cutting-edge AI, the app supports grading of diverse assignment formats including PDFs, images (PNG), handwritten submissions converted via OCR, and text documents.

Teachers and teaching assistants can upload or link slides and solution baselines, which the AI uses to create and suggest detailed grading criteria and rubrics. The app supports flexible customization of grading criteria for each subtask, facilitating consistent and objective evaluation.

Unique to TAAI is its multi-instructor grading capability, allowing authorized users to grade assignments posted by any instructor within shared Google Classroom courses. Graded results and feedback can be stored securely, exported to Google Sheets, and optionally pushed back as rubrics to Google Classroom.

Additional functionality includes configurable late submission policies with automatic deductions, and a feedback loop enabling users to suggest improvements to the AI's grading model, continuously enhancing accuracy and fairness.

Designed for modern educators, TAAI significantly reduces grading workload, improves consistency, and provides actionable insights to support student success.

## Features
1. Knowledge Base Integration  
- Upload slides or documents to build assignment knowledge bases for AI reference.

2. Google Classroom Connection  
- Connect teacher accounts via Google Classroom API.  
- Import assignments from all instructors in the connected classes to enable grading across instructors.

3. File and Format Support  
- Support PDF and PNG submissions with OCR to convert images to text.  
- Expand to other formats as needed.

4. Criteria Creation and Suggestions  
- Allow users to create and customize grading criteria for each subtask.  
- Provide AI-generated suggestions for criteria based on baseline solutions.

5. Baseline Solution Input  
- Users can upload model solutions to assist AI in breaking down assignments and suggesting rubrics.

6. Grade Storage and Retrieval  
- Store calculated grades securely and allow retrieval or override.

7. User Feedback Loop  
- Enable users to add feedback/suggestions on AI-assigned grades for iterative model improvement.

8. Export and Integration  
- Export grades and rubric data to Google Sheets.  
- Optionally push rubric and grading info back to Google Classroom assignments.

9. Late Submission Policy  
- Configure late penalty rules with flexible deduction amounts and deadlines.

10. Multi-Instructor Grading  
- Allow grading of assignments created by any instructor in the connected Google Classroom courses.  
- Implement permission and role management aligned with Google Classroom roles (e.g., co-teacher access) so authorized users can grade others' assignments.

# Software Requirements:

## Functional Requirements:  
- Authentication and Authorization: Secure login and Google Classroom OAuth with multi-account support.  
- Assignment Sync: Import assignments from all instructors within connected classes.  
- File Processing: OCR for PDF/PNG and text extraction for grading input.  
- Criteria Management: Create, customize, and store grading criteria and rubrics.  
- Solution Upload: Input baseline solutions to guide AI rubric generation.  
- AI Grading Engine: Automatically analyze submissions, apply criteria, and assign marks.  
- Grade Management: Store, retrieve, and update marks and feedback.  
- Feedback Collection: Interface to collect user feedback on grades for AI learning.  
- Data Export: Export to Google Sheets and sync rubrics back to Google Classroom.  
- Late Submission Handling: Implement late policies with configurable penalty settings.  
- Multi-Instructor Role Support: Ability to detect user roles and permissions to grade assignments not created by self, with UI to select and manage assignments by instructor.

## Non-Functional Requirements:  
- Security: Data encryption at rest and in transit, role-based access control.  
- Usability: Intuitive user interface for managing assignments, grading, criteria, and feedback.  
- Scalability: Support multiple classes, instructors, and large volumes of submissions.  
- Reliability: Ensure synchronization with Google Classroom is robust and fault-tolerant.  
- Privacy: Comply with student data privacy laws and policies.