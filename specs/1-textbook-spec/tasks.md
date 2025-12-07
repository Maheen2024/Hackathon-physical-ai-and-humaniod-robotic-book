---
description: "Task list for Physical AI & Humanoid Robotics textbook project"
---

# Tasks: Physical AI & Humanoid Robotics Textbook

**Input**: Design documents from `/specs/1-textbook-spec/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project directory structure with backend, frontend, and content folders
- [X] T002 [P] Initialize Docusaurus project with `npx create-docusaurus@latest textbook-site classic`
- [X] T003 [P] Initialize Python project with FastAPI dependencies in backend directory
- [X] T004 [P] Create content directory structure with modules and diagrams folders

---
## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T005 Set up database schema for Neon Postgres with User, Module, Chapter, ContentBlock, ChatSession, ChatMessage, Translation, and UserProgress tables
- [X] T006 [P] Create backend models for all entities in src/models/ based on data-model.md
- [X] T007 [P] Set up Qdrant collection for content embeddings with proper schema
- [X] T008 Create database migration files for all entity schemas
- [X] T009 [P] Set up Better-Auth configuration for user authentication
- [X] T010 Configure environment variables for backend and frontend
- [X] T011 Set up Docker configuration for local development with Postgres, Qdrant, and application services

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---
## Phase 3: User Story 1 - Student Learning Physical AI & Robotics (Priority: P1) 🎯 MVP

**Goal**: Students can access comprehensive educational content about physical AI and humanoid robotics through an interactive textbook that adapts to their skill level and available hardware.

**Independent Test**: Can be fully tested by having a student navigate through modules, access content appropriate for their skill level, and use the AI chatbot for clarification.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T012 [P] [US1] Contract test for modules endpoint in tests/contract/test_modules.py
- [ ] T013 [P] [US1] Integration test for chapter access with personalization in tests/integration/test_chapters.py

### Implementation for User Story 1

- [ ] T014 [P] [US1] Create Module model in backend/src/models/module.py
- [ ] T015 [P] [US1] Create Chapter model in backend/src/models/chapter.py
- [X] T016 [US1] Implement ModuleService in backend/src/services/module_service.py
- [X] T017 [US1] Implement ChapterService in backend/src/services/chapter_service.py
- [X] T018 [US1] Create modules endpoint GET /modules in backend/src/api/modules.py
- [X] T019 [US1] Create chapter endpoint GET /chapters/{chapterId} with personalization in backend/src/api/chapters.py
- [X] T020 [US1] Create basic Docusaurus pages for textbook navigation in frontend/src/pages/
- [X] T021 [US1] Create content for ROS 2 module (4 chapters) in content/modules/01-ros2/
- [X] T022 [US1] Create content for Gazebo & Unity module (4 chapters) in content/modules/02-gazebo-unity/
- [X] T023 [US1] Create content for NVIDIA Isaac module (4 chapters) in content/modules/03-nvidia-isaac/
- [X] T024 [US1] Create content for Vision-Language-Action module (4 chapters) in content/modules/04-vla/
- [X] T025 [US1] Create content for Autonomous Humanoid capstone (6 chapters) in content/modules/05-autonomous-humanoid/
- [X] T026 [US1] Add diagram placeholders to all modules as TODO items
- [X] T027 [US1] Add ROS/Gazebo/Isaac code examples to each module
- [X] T028 [US1] Implement basic Docusaurus theme customization for textbook in docusaurus.config.js

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---
## Phase 4: User Story 2 - Interactive AI Assistance (Priority: P2)

**Goal**: Students can ask questions about the textbook content and receive intelligent responses that are contextual to the material they're studying.

**Independent Test**: Can be tested by having a user interact with the chatbot and verify that responses are relevant to the textbook content.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T029 [P] [US2] Contract test for chat endpoints in tests/contract/test_chat.py
- [ ] T030 [P] [US2] Integration test for RAG functionality in tests/integration/test_rag.py

### Implementation for User Story 2

- [ ] T031 [P] [US2] Create ChatSession model in backend/src/models/chat_session.py
- [ ] T032 [P] [US2] Create ChatMessage model in backend/src/models/chat_message.py
- [ ] T033 [US2] Implement ChatService in backend/src/services/chat_service.py
- [ ] T034 [US2] Create chat endpoints GET/POST /chat/sessions and GET/POST /chat/sessions/{sessionId}/messages in backend/src/api/chat.py
- [ ] T035 [US2] Implement RAG backend service for text embedding and retrieval in backend/src/services/rag_service.py
- [ ] T036 [US2] Create text chunking and embedding pipeline in backend/src/utils/embedding_utils.py
- [ ] T037 [US2] Implement semantic search functionality in backend/src/services/search_service.py
- [ ] T038 [US2] Create RAG response generation service in backend/src/services/rag_response_service.py
- [ ] T039 [US2] Add OpenAI API integration for chat responses in backend/src/services/openai_service.py
- [ ] T040 [US2] Create chat widget component with Docusaurus integration in frontend/src/components/ChatWidget.js
- [ ] T041 [US2] Implement "highlight text → ask AI" functionality in frontend/src/components/HighlightToAsk.js
- [ ] T042 [US2] Integrate chat widget with backend API in frontend/src/services/chat_api.js

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---
## Phase 5: User Story 3 - Personalized Learning Experience (Priority: P3)

**Goal**: Content adapts to user's skill level (beginner/intermediate/advanced) and available hardware to make learning more relevant and practical.

**Independent Test**: Can be tested by verifying that different skill levels see different content complexity and hardware-specific examples.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T043 [P] [US3] Contract test for user profile endpoint in tests/contract/test_auth.py
- [ ] T044 [P] [US3] Integration test for content personalization in tests/integration/test_personalization.py

### Implementation for User Story 3

- [ ] T045 [P] [US3] Create User model with skill_level and hardware_profile fields in backend/src/models/user.py
- [ ] T046 [P] [US3] Create UserProgress model in backend/src/models/user_progress.py
- [ ] T047 [US3] Implement UserService for profile management in backend/src/services/user_service.py
- [ ] T048 [US3] Implement UserProgressService in backend/src/services/user_progress_service.py
- [ ] T049 [US3] Create auth endpoints POST /auth/register and POST /auth/login with profile collection in backend/src/api/auth.py
- [ ] T050 [US3] Create progress endpoint GET/POST /progress in backend/src/api/progress.py
- [ ] T051 [US3] Implement skill level detection and content filtering in backend/src/services/personalization_service.py
- [ ] T052 [US3] Create hardware profile management system in backend/src/services/hardware_service.py
- [ ] T053 [US3] Develop content variation engine for difficulty levels in backend/src/services/content_variation_service.py
- [ ] T054 [US3] Implement hardware-specific content adaptation in backend/src/services/hardware_content_service.py
- [ ] T055 [US3] Create content personalization UI elements in frontend/src/components/PersonalizeContent.js
- [ ] T056 [US3] Add "Personalize Content" button functionality in frontend/src/components/PersonalizeButton.js
- [ ] T057 [US3] Integrate personalization with chapter content rendering in frontend/src/pages/Chapter.js

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---
## Phase 6: User Story 4 - Multilingual Accessibility (Priority: P4)

**Goal**: Students can access textbook content in Urdu to improve comprehension and inclusivity.

**Independent Test**: Can be tested by verifying that content can be switched to Urdu and back to English.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T058 [P] [US4] Contract test for translation endpoint in tests/contract/test_translation.py
- [ ] T059 [P] [US4] Integration test for language switching in tests/integration/test_i18n.py

### Implementation for User Story 4

- [ ] T060 [P] [US4] Create Translation model in backend/src/models/translation.py
- [ ] T061 [US4] Implement TranslationService in backend/src/services/translation_service.py
- [ ] T062 [US4] Create translation endpoint POST /translate in backend/src/api/translation.py
- [ ] T063 [US4] Set up i18n infrastructure for Docusaurus with Urdu support
- [ ] T064 [US4] Create Urdu translation API integration in backend/src/services/urdu_translation_service.py
- [ ] T065 [US4] Implement translation caching system in backend/src/services/translation_cache_service.py
- [ ] T066 [US4] Create Urdu translation toggle button in frontend/src/components/TranslateToUrduButton.js
- [ ] T067 [US4] Translate core UI elements to Urdu in frontend/i18n/
- [ ] T068 [US4] Implement RTL layout support for Urdu in frontend/src/css/rtl.css
- [ ] T069 [US4] Integrate translation functionality with chapter content in frontend/src/pages/Chapter.js

**Checkpoint**: All user stories should now be independently functional

---
## Phase 7: Deployment & Infrastructure

**Purpose**: Prepare the application for deployment to GitHub Pages and Vercel

- [ ] T070 [P] Set up GitHub Actions for CI/CD pipeline
- [ ] T071 [P] Configure GitHub Pages deployment for frontend
- [ ] T072 [P] Set up Vercel deployment configuration for backend
- [ ] T073 Create environment-specific configurations for dev/staging/prod
- [ ] T074 Create deployment documentation in docs/deployment.md
- [ ] T075 Set up monitoring and logging for production environments
- [ ] T076 Implement performance optimization for both frontend and backend
- [ ] T077 Create health check endpoints for monitoring

---
## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4)
- **Deployment (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
3. Stories complete and integrate independently

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence