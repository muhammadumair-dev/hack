# Data Model: AI-Native Textbook Generation

**Feature**: 1-ai-textbook-generation
**Created**: 2025-12-22
**Status**: Draft

## Entity Definitions

### User
**Description**: Represents a registered user of the textbook platform

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | string | Required, Unique | Unique identifier for the user |
| email | string | Optional, Unique | User's email address |
| preferences | object | Optional | User's personalization settings |
| created_at | timestamp | Required | Account creation timestamp |
| updated_at | timestamp | Required | Last update timestamp |

**Validation Rules**:
- Email must be valid if provided
- Preferences object must follow defined schema

### TextbookChapter
**Description**: Represents a chapter in the AI textbook

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | string | Required, Unique | Unique identifier for the chapter |
| title | string | Required | Title of the chapter |
| content | string | Required | Full text content of the chapter |
| order | integer | Required | Sequential order of the chapter |
| metadata | object | Optional | Additional information about the chapter |

**Validation Rules**:
- Order must be unique within the textbook
- Content must not be empty
- Title must be under 200 characters

### AIQuery
**Description**: Represents a user's query to the AI assistant

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | string | Required, Unique | Unique identifier for the query |
| user_id | string | Optional | Reference to the user who made the query |
| query_text | string | Required | The text of the user's question |
| timestamp | timestamp | Required | When the query was made |
| source_chapters | array | Optional | Chapters referenced in the response |

**Validation Rules**:
- Query text must be between 5 and 1000 characters
- User ID must reference an existing user if provided

### AIResponse
**Description**: Represents the AI's response to a user query

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | string | Required, Unique | Unique identifier for the response |
| query_id | string | Required | Reference to the corresponding query |
| response_text | string | Required | The AI-generated response text |
| source_chunks | array | Required | Text chunks used to generate the response |
| timestamp | timestamp | Required | When the response was generated |

**Validation Rules**:
- Response text must not be empty
- Query ID must reference an existing query
- Source chunks must reference valid content from textbook

## Relationships

```
User (1) -- (N) AIQuery
AIQuery (1) -- (1) AIResponse
TextbookChapter (N) -- (N) AIResponse (through source_chunks)
```

## State Transitions

### User Preferences
- Default: Basic settings (standard font, light theme)
- Updated: When user modifies personalization settings
- Applied: On each page load based on user's stored preferences

## Indexes

### Required Indexes
1. **TextbookChapter.order**: For efficient sequential access
2. **AIQuery.timestamp**: For query history and analytics
3. **User.email**: For authentication lookups

### Performance Considerations
- Textbook content will be stored in vector database (Qdrant) for semantic search
- Regular indexes on frequently queried fields
- Caching layer for frequently accessed textbook content