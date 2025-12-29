# TAAI Development & DevOps TODO List

## Backend Development

### Google Classroom Integration
- [x] Implement file upload from submissions
- [ ] Create file download/retrieval endpoints
- [ ] Add file type validation and virus scanning
- [ ] Implement secure file storage with access control
- [x] Add API endpoints for Google Classroom sync
- [x] Add Row Level Security (RLS) policies for all tables
- [ ] Implement proper authorization checks in all endpoints
- [ ] Add rate limiting to API endpoints
- [ ] Implement CSRF protection
### Assignments
- [ ] Create assignment endpoints (list, get, create, update, delete)
- [ ] Implement assignment submission tracking
- [ ] Add rubric support for grading

### Grading & AI
- [ ] Integrate Anthropic API for AI-powered grading
- [ ] Create grading endpoints (grade assignment, get grades, bulk grade)
- [ ] Implement feedback generation using AI
- [ ] Add plagiarism detection
- [ ] Create grade analytics and reporting endpoints

### File Handling
- [ ] Implement file upload from submissions
- [ ] Create file download/retrieval endpoints
- [ ] Add file type validation and virus scanning
- [ ] Implement secure file storage with access control

### Security & RLS
- [ ] Add Row Level Security (RLS) policies for all tables
- [ ] Implement proper authorization checks in all endpoints
- [ ] Add rate limiting to API endpoints
- [ ] Implement CSRF protection

### Testing
- [ ] Write unit tests for Google Classroom service
- [ ] Write unit tests for sync service
- [ ] Create integration tests for API endpoints
- [ ] Add backend API tests to CI/CD pipeline

---

## Frontend Development

### Authentication
- [x] Add Google Classroom OAuth2 connection button
- [ ] Create Google Classroom callback/redirect handler
- [ ] Add connection status indicator in dashboard
- [ ] Implement token refresh and session management
- [ ] Add logout/disconnect from Google Classroom

### Views & Components
- [ ] Complete DashboardView (show sync status, connected classrooms)
- [ ] Complete ClassroomsView (list all classrooms, search/filter)
- [ ] Complete ClassroomDetailView (show assignments, students)
- [ ] Complete AssignmentDetailView (show submissions, grade submissions)
- [ ] Complete GradingView (bulk grading interface, AI feedback)
- [ ] Add loading states and error handling to all views
- [ ] Create reusable components (card, modal, button, form)
- [ ] Add breadcrumb navigation

### Features
- [ ] Implement classroom sync button with progress indicator
- [ ] Add assignment creation form
- [ ] Create submission review interface
- [ ] Build grading interface with AI suggestions

## Additions from PROPOSAL.md & PROJECT_SUMMARY.md

These items were missing from the original TODO and are added for completeness.

### Backend / Grading & Integrations
 - [ ] Integrate Anthropic API for AI-powered grading
 - [ ] Create grading endpoints (grade assignment, get grades, bulk grade)
 - [ ] Implement feedback generation using AI
 - [ ] Push rubric and grades back to Google Classroom via API
 - [ ] Add plagiarism detection

### OCR & File Processing
 - [ ] Implement PDF text extraction pipeline (pdf2image / text layer)
 - [ ] Add image OCR for PNG/JPEG submissions (Tesseract pipeline)
 - [ ] Implement handwriting recognition and post-processing

### Notifications & Realtime
 - [ ] Implement backend email notification service for events (new submissions, grades)
 - [ ] Implement real-time updates via WebSocket for live grading/status

### Security, Testing & ML Ops
 - [ ] Create tests to verify Row Level Security (RLS) policies
 - [ ] Implement AI feedback ingestion pipeline (anonymize data, store feedback)

### Export & Reporting
 - [ ] Implement Google Sheets export and CSV/PDF reports for grades

### Small additions / housekeeping
 - [ ] Create file download/retrieval endpoints with access control
 - [ ] Add file type validation and virus scanning pipeline
- [ ] Add bulk actions for grading
- [ ] Implement search and filter for classrooms/assignments
- [ ] Create export grades functionality (CSV, Google Sheets)
- [ ] Add dark mode toggle

### UI/UX Improvements
- [ ] Add animations and transitions
- [ ] Improve responsive design for mobile
- [ ] Add keyboard navigation
- [ ] Create accessible forms with proper labels
- [ ] Add tooltip help for features
- [ ] Implement error boundary components
- [ ] Add loading skeletons for better UX

### Testing
- [ ] Write unit tests for stores
- [ ] Create component tests for views
- [ ] Add E2E tests for critical user flows
- [ ] Add frontend tests to CI/CD pipeline

---

## Database & Data

### Schema Updates
- [ ] Add tables for assignments (if not already done)
- [ ] Add tables for student submissions
- [ ] Add tables for grades and feedback
- [ ] Add tables for audit logs
- [ ] Create indexes for frequently queried columns
- [ ] Add foreign key constraints

### Migrations
- [ ] Document all migration files
- [ ] Test migrations on staging environment
- [ ] Plan rollback strategy for each migration

### Backup & Recovery
- [ ] Set up automated database backups
- [ ] Test backup recovery procedure
- [ ] Document backup retention policy

---

## DevOps & Deployment

### Environment Setup
- [ ] Configure production environment variables
- [ ] Set up Google Classroom OAuth credentials in production
- [ ] Configure Anthropic API key securely
- [ ] Set up Supabase production database

### CI/CD Pipeline
- [ ] Set up GitHub Actions for automated testing
- [ ] Add frontend build and test workflow
- [ ] Add backend linting and test workflow
- [ ] Set up automated deployments to staging
- [ ] Configure production deployment approvals
- [ ] Add database migration checks to pipeline

### Infrastructure
- [ ] Choose and configure hosting for backend (AWS, Heroku, Railway, etc.)
- [ ] Set up domain name and SSL certificates
- [ ] Configure CORS for production domain
- [ ] Set up CDN for static assets
- [ ] Configure API rate limiting

### Monitoring & Logging
- [ ] Set up error tracking (Sentry or similar)
- [ ] Implement request logging
- [ ] Add performance monitoring
- [ ] Create alerts for critical errors
- [ ] Set up uptime monitoring
- [ ] Create dashboard for monitoring metrics

### Security
- [ ] Enable HTTPS everywhere
- [ ] Set up WAF (Web Application Firewall)
- [ ] Configure DDoS protection
- [ ] Implement secrets management (AWS Secrets Manager, etc.)
- [ ] Set up security headers (HSTS, CSP, etc.)
- [ ] Enable database encryption at rest
- [ ] Implement API authentication tokens

### Documentation
- [ ] Create API documentation (OpenAPI/Swagger)
- [ ] Write deployment guide
- [ ] Document environment variables
- [ ] Create troubleshooting guide
- [ ] Document data backup and recovery procedures
- [ ] Create architecture diagram

---

## Google Classroom Setup

### Prerequisites for Users
- [ ] Create Google Cloud project
- [ ] Enable Google Classroom API
- [ ] Create OAuth2 credentials (Web application)
- [ ] Set authorized redirect URIs
- [ ] Generate Client ID and Secret
- [ ] Document setup process for users

---

## Optional Enhancements

### Features
- [ ] Add support for multiple rubrics
- [ ] Implement plagiarism detection integration
- [ ] Add student peer review functionality
- [ ] Create assignment templates
- [ ] Add calendar view for assignments
- [ ] Implement notifications for new submissions
- [ ] Add grade statistics and analytics
- [ ] Create custom grading workflows

### Performance
- [ ] Optimize database queries
- [ ] Implement caching for frequently accessed data
- [ ] Add pagination for large datasets
- [ ] Implement lazy loading for views

### Integration
- [ ] Add LMS integrations (Canvas, Blackboard)
- [ ] Implement webhook support
- [ ] Create public API for third-party integrations
- [ ] Add Slack notifications

---

## Known Issues & Technical Debt

- [ ] Review and optimize backend imports
- [ ] Add comprehensive error handling throughout
- [ ] Add input validation for all API endpoints
- [ ] Refactor large components if needed
- [ ] Update dependencies regularly
- [ ] Add TypeScript strict mode checks

