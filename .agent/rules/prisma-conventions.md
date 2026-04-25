# Context: Database & Prisma ORM Standards

When interacting with the database schema or writing service-level logic, adhere to these rules:

## 1. Prisma Schema Management

- **Naming Conventions:** Use PascalCase for model names and camelCase for field names.

- **Mapping:** Always use @@map("table_name") to ensure database tables use snake_case while keeping TypeScript models in PascalCase.

- **Relationships:** Explicitly define relation fields and use @relation decorators for clarity on delete/update behaviors (e.g., onDelete: Cascade).

## 2. Service Layer Implementation

- **Dependency Injection:** Always inject the PrismaService via the constructor.

- **Type Safety:** Use Prisma’s generated types (e.g., UserCreateInput or UserUpdateInput) for internal service methods to ensure data consistency.

- **Select/Include:** Avoid fetching entire objects (select \*). Use the select or include options to fetch only the fields required for the specific operation to optimize performance.

## 3. Performance & Safety

- **Transactions:** Use $transaction for operations that involve multiple dependent writes to ensure atomicity.

- **Soft Deletes:** If the model has a deletedAt field, ensure all find queries include { where: { deletedAt: null } }.

- **Validation:** Ensure DTO values are validated before being passed to Prisma to prevent database-level constraint errors.
