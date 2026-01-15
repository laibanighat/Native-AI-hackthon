---
name: frontend-skill
description: Build frontend pages, reusable components, layouts, and apply consistent styling.
---

# Frontend Skill – Pages, Components & Styling

## Instructions

1. **Page Construction**
   - Build application pages using a clear structure
   - Organize pages by route or feature
   - Ensure proper navigation between pages

2. **Component Development**
   - Create reusable UI components
   - Keep components small and focused
   - Pass data through well-defined props

3. **Layout Design**
   - Implement consistent layouts across pages
   - Use headers, footers, and shared wrappers
   - Support responsive layouts for all screen sizes

4. **Styling**
   - Apply consistent styling using CSS, Tailwind, or similar tools
   - Follow a design system or style guide
   - Ensure responsive and accessible UI

## Best Practices
- Reuse components whenever possible  
- Keep styling consistent across the app  
- Design mobile-first layouts  
- Use semantic HTML  
- Ensure accessibility and responsiveness  

## Example Structure
```jsx
function Page() {
  return (
    <Layout>
      <Header />
      <MainContent />
      <Footer />
    </Layout>
  );
}
