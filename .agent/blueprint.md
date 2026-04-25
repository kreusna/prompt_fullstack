# Mission Blueprint: Bloom & Byte Flower Shop

## 1. Project Architecture
- **Root Directory:** `/flower-shop-system`
- **Backend:** `/backend` (NestJS, TypeScript)
- **Frontend:** `/frontend` (Next.js 15, Tailwind CSS, Lucide Icons)
- **Database:** PostgreSQL (Local)
- **ORM:** Prisma

## 2. Technical Specifications

### Backend (NestJS)
- **Modules:** `Products`, `Cart`, `Database`
- **Database Schema:**
  - `Product`: id, name, description, price, stock, imageUrl, category.
  - `CartItem`: id, productId, quantity, sessionId.
- **Features:** - Prisma integration with PostgreSQL.
  - CRUD endpoints for Products.
  - Logic for managing a persistent cart via `sessionId`.
  - Migration script to initialize the schema.
  - Seed script to populate 10+ flower products with realistic mock data.

### Frontend (Next.js)
- **Pages:**
  - `/`: Hero section + Product Grid.
  - `/cart`: Summary of items and total price.
- **Components:**
  - `ProductCard`: Displays image, price, and "Add to Cart" button.
  - `Navbar`: Includes a cart counter badge.
- **State Management:** Simple `fetch` calls to backend; local state for immediate cart feedback.

## 3. Simultaneous Execution Tasks
1. **Scaffold:** - Run `nest new backend` and `npx create-next-app@latest frontend`.
2. **Database:**
   - Initialize Prisma in `/backend`.
   - Create `schema.prisma`.
   - Execute `npx prisma migrate dev --name init`.
3. **Seeding:**
   - Create `prisma/seed.ts` with mock data (Roses, Tulips, Orchids, etc.).
   - Run `npx prisma db seed`.
4. **API Integration:**
   - Develop `GET /products` in NestJS.
   - Develop `ProductGrid` in Next.js to consume the API.
5. **Cart Logic:**
   - Develop `POST /cart` in NestJS.
   - Connect "Add to Cart" button in Next.js to the API.

## 4. Connection Details
- **Backend URL:** `http://localhost:3000`
- **Frontend URL:** `http://localhost:3001`
- **CORS:** Enable in NestJS to allow requests from the frontend.