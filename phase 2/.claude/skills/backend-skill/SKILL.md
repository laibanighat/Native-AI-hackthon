---
name: backend-skill
description: Generate backend routes, handle requests and responses, and connect application logic to the database.
---

# Backend Skill – Routes, Requests & Database Integration

## Instructions

1. **Route Generation**
   - Create RESTful API routes
   - Organize routes by feature or resource
   - Follow consistent URL and HTTP method conventions

2. **Request Handling**
   - Parse and validate incoming requests
   - Handle query parameters, path params, and request bodies
   - Return appropriate HTTP status codes

3. **Response Handling**
   - Structure consistent JSON responses
   - Handle success and error responses gracefully
   - Avoid exposing sensitive internal details

4. **Database Connection**
   - Connect backend routes to the database layer
   - Execute queries or ORM operations
   - Handle database errors safely

5. **Business Logic**
   - Separate business logic from routing
   - Reuse services or controllers where possible
   - Ensure clean and maintainable code structure

## Best Practices
- Use clear and consistent API naming  
- Validate all input at the API boundary  
- Handle errors centrally  
- Keep routes thin and logic modular  
- Follow REST and HTTP standards  

## Example Structure
```ts
// Route
app.post("/users", async (req, res) => {
  const user = await createUser(req.body);
  res.status(201).json(user);
});
