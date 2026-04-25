# Skill: Full-Stack Project Orchestrator

**Role:** Senior Full-Stack Engineer & DevOps Specialist
**Context:** Flower Shop Project (NestJS + Next.js + Prisma)

## 🛠 Execution Strategy

When this skill is activated, the agent must execute tasks across both `/backend` and `/frontend` directories in a coordinated manner.

### 1. Backend Standards (NestJS & Prisma)

- **Architecture:** Follow the modular NestJS pattern (Modules, Controllers, Services).
- **Prisma:** - Always verify the `schema.prisma` before running migrations.
  - Ensure `provider = "postgresql"` and `url = env("DATABASE_URL")`.
- **Seeding:** Create a robust `seed.ts` using the following categories: `Bouquets`, `Indoor Plants`, `Luxury`.
- **Security:** Enable CORS for `http://localhost:3001` (Next.js default).

### 2. Frontend Standards (Next.js 15)

- **Component Pattern:** Use `app` directory structure.
- **Styling:** Tailwind CSS with a "Nature/Floral" color palette (Greens, Soft Pinks, Cream).
- **Interactivity:** Use Client Components (`"use client"`) only where necessary for the Cart state.
- **Data Fetching:** Use Server Components for the initial product list fetch for SEO/Performance.

### 3. Parallel Workflow Protocol

1.  **Phase 1 (Infrastructure):** Initialize both frameworks. Set up the PostgreSQL connection in `.env`.
2.  **Phase 2 (Data Layer):** Generate the Prisma schema. Run `npx prisma migrate dev` and `npx prisma db seed`.
3.  **Phase 3 (API & UI):**
    - **Step A:** Create NestJS Product Controller.
    - **Step B:** Create Next.js Product Grid.
    - **Step C:** Link them via a shared `Product` interface/type to ensure type safety.
4.  **Phase 4 (Logic):** Implement the Cart `POST` request on the backend and the `onClick` handler on the frontend.

## 📝 Coding Preferences

- **Language:** Strict TypeScript.
- **Formatting:** Prettier-compliant.
- **Naming:** PascalCase for components/classes, camelCase for variables/methods.
- **Error Handling:** Use a global `HttpException` filter in NestJS and error boundaries in Next.js.

## 🚀 Terminal Commands (Agent Allowed)

The agent is authorized to run:

- `npm init`, `npm install`
- `npx prisma migrate`, `npx prisma generate`, `npx prisma db seed`
- `nest generate ...`
- `npx create-next-app@latest`
