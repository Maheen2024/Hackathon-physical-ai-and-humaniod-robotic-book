# Data Model: Physical AI & Humanoid Robotics Textbook

**Date**: 2025-12-06
**Feature**: 1-textbook-spec

## Entity Definitions

### User
**Description**: Represents a student using the textbook platform
**Fields**:
- `id` (UUID, primary key): Unique identifier for the user
- `email` (string, unique, required): User's email address
- `name` (string, required): User's full name
- `created_at` (timestamp): Account creation date
- `updated_at` (timestamp): Last update date
- `skill_level` (enum: 'beginner', 'intermediate', 'advanced', default: 'beginner'): User's self-assessed skill level
- `hardware_profile` (jsonb): JSON object containing user's hardware capabilities (e.g., {'ros_version': 'humble', 'simulator': 'gazebo', 'isaac_version': '2023.1'})
- `language_preference` (string, default: 'en'): Preferred language code (e.g., 'en', 'ur')
- `learning_progress` (jsonb): JSON object tracking progress per module/chapter
- `auth_provider` (string): Authentication provider (e.g., 'email', 'google', 'github')

### Module
**Description**: Represents a major section of the textbook (ROS 2, Gazebo & Unity, etc.)
**Fields**:
- `id` (UUID, primary key): Unique identifier for the module
- `title` (string, required): Module title (e.g., "ROS 2", "Gazebo & Unity")
- `slug` (string, unique, required): URL-friendly identifier
- `description` (text): Brief description of the module
- `order` (integer): Display order for modules
- `created_at` (timestamp): Creation date
- `updated_at` (timestamp): Last update date

### Chapter
**Description**: Represents a chapter within a module
**Fields**:
- `id` (UUID, primary key): Unique identifier for the chapter
- `module_id` (UUID, foreign key to Module): Reference to parent module
- `title` (string, required): Chapter title
- `slug` (string, unique, required): URL-friendly identifier
- `content` (text): The chapter content in Markdown format
- `difficulty_level` (enum: 'beginner', 'intermediate', 'advanced'): Target skill level
- `hardware_requirements` (jsonb): JSON object specifying required hardware/simulators
- `learning_objectives` (text[]): Array of learning objectives for the chapter
- `order` (integer): Display order within the module
- `created_at` (timestamp): Creation date
- `updated_at` (timestamp): Last update date

### ContentBlock
**Description**: Represents a segment of content that can be embedded for RAG system
**Fields**:
- `id` (UUID, primary key): Unique identifier for the content block
- `chapter_id` (UUID, foreign key to Chapter): Reference to parent chapter
- `content` (text, required): The actual content text
- `content_type` (enum: 'text', 'code', 'diagram', 'exercise', 'example'): Type of content
- `difficulty_level` (enum: 'beginner', 'intermediate', 'advanced'): Difficulty level
- `embedding_id` (string): Reference to the vector embedding in Qdrant
- `order` (integer): Display order within the chapter
- `created_at` (timestamp): Creation date
- `updated_at` (timestamp): Last update date

### ChatSession
**Description**: Represents a conversation between a user and the AI assistant
**Fields**:
- `id` (UUID, primary key): Unique identifier for the session
- `user_id` (UUID, foreign key to User): Reference to the user
- `title` (string): Brief title for the conversation
- `created_at` (timestamp): Session creation date
- `updated_at` (timestamp): Last interaction date
- `is_active` (boolean, default: true): Whether the session is active

### ChatMessage
**Description**: Represents a single message in a chat session
**Fields**:
- `id` (UUID, primary key): Unique identifier for the message
- `session_id` (UUID, foreign key to ChatSession): Reference to the session
- `sender_type` (enum: 'user', 'ai'): Who sent the message
- `content` (text, required): The message content
- `context` (jsonb): Context information (e.g., selected text, chapter reference)
- `created_at` (timestamp): Message creation date
- `relevant_content_ids` (UUID[]): Array of content block IDs used to generate AI response

### Translation
**Description**: Represents translated versions of content
**Fields**:
- `id` (UUID, primary key): Unique identifier for the translation
- `content_block_id` (UUID, foreign key to ContentBlock): Reference to original content
- `language_code` (string, required): Language code (e.g., 'ur', 'es')
- `translated_content` (text, required): The translated content
- `status` (enum: 'pending', 'translated', 'reviewed', default: 'pending'): Translation status
- `created_at` (timestamp): Creation date
- `updated_at` (timestamp): Last update date

### UserProgress
**Description**: Tracks user progress through chapters and modules
**Fields**:
- `id` (UUID, primary key): Unique identifier for the progress record
- `user_id` (UUID, foreign key to User): Reference to the user
- `chapter_id` (UUID, foreign key to Chapter): Reference to the chapter
- `progress_percentage` (integer, 0-100): Completion percentage
- `time_spent_seconds` (integer): Time spent on the chapter in seconds
- `last_accessed_at` (timestamp): When the chapter was last accessed
- `completed_at` (timestamp): When the chapter was completed
- `notes` (text): User's personal notes on the chapter

## Relationships

### Module → Chapter
- One-to-Many: A Module has many Chapters
- Foreign Key: `chapter.module_id` → `module.id`
- Cascade: When a Module is deleted, its Chapters are also deleted

### Chapter → ContentBlock
- One-to-Many: A Chapter has many ContentBlocks
- Foreign Key: `content_block.chapter_id` → `chapter.id`
- Cascade: When a Chapter is deleted, its ContentBlocks are also deleted

### User → ChatSession
- One-to-Many: A User has many ChatSessions
- Foreign Key: `chat_session.user_id` → `user.id`
- Cascade: When a User is deleted, their ChatSessions are also deleted

### ChatSession → ChatMessage
- One-to-Many: A ChatSession has many ChatMessages
- Foreign Key: `chat_message.session_id` → `chat_session.id`
- Cascade: When a ChatSession is deleted, its ChatMessages are also deleted

### ContentBlock → Translation
- One-to-Many: A ContentBlock can have many Translations (one per language)
- Foreign Key: `translation.content_block_id` → `content_block.id`
- Cascade: When a ContentBlock is deleted, its Translations are also deleted

### User → UserProgress
- One-to-Many: A User has many UserProgress records
- Foreign Key: `user_progress.user_id` → `user.id`
- Cascade: When a User is deleted, their UserProgress records are also deleted

### Chapter → UserProgress
- One-to-Many: A Chapter has many UserProgress records
- Foreign Key: `user_progress.chapter_id` → `chapter.id`
- Cascade: When a Chapter is deleted, its UserProgress records are also deleted

## Validation Rules

### User
- Email must be valid email format
- Skill level must be one of the defined enum values
- Language preference must be a supported language code
- Cannot have duplicate emails

### Module
- Title and slug are required
- Slug must be unique across all modules
- Order must be a positive integer

### Chapter
- Title and slug are required
- Slug must be unique within the module
- Module ID must reference an existing module
- Order must be a positive integer

### ContentBlock
- Content is required
- Chapter ID must reference an existing chapter
- Difficulty level must be one of the defined enum values

### ChatSession
- User ID must reference an existing user

### ChatMessage
- Session ID must reference an existing session
- Sender type must be 'user' or 'ai'
- Content is required

### Translation
- Content block ID must reference an existing content block
- Language code and translated content are required
- Combination of content_block_id and language_code must be unique

### UserProgress
- User ID must reference an existing user
- Chapter ID must reference an existing chapter
- Progress percentage must be between 0 and 100
- Combination of user_id and chapter_id must be unique