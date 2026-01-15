---
name: database-skill
description: Design and manage database schemas including table creation, migrations, and relational structure.
---

# Database Skill – Tables, Migrations & Schema Design

## Instructions

1. **Schema Design**
   - Design normalized database schemas
   - Define tables with clear relationships
   - Choose appropriate data types and constraints

2. **Table Creation**
   - Create tables with primary keys and foreign keys
   - Apply unique, not-null, and index constraints
   - Ensure data integrity and consistency

3. **Migrations**
   - Write safe, reversible database migrations
   - Handle schema changes without data loss
   - Version and track migration history

4. **Relationships**
   - Implement one-to-one, one-to-many, and many-to-many relations
   - Enforce referential integrity
   - Use cascading rules carefully

## Best Practices
- Use meaningful table and column names  
- Prefer UUIDs for primary keys when possible  
- Index frequently queried columns  
- Avoid breaking changes in migrations  
- Keep schema changes backward-compatible  

## Example Structure
```sql
CREATE TABLE users (
  id UUID PRIMARY KEY,
  email TEXT UNIQUE NOT NULL,
  password_hash TEXT NOT NULL,
  created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE posts (
  id UUID PRIMARY KEY,
  user_id UUID REFERENCES users(id),
  title TEXT NOT NULL,
  content TEXT
);
