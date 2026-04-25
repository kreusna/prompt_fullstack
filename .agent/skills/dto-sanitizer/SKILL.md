---
name: dto-sanitizer
description: A comprehensive skill to refactor NestJS endpoints. It replaces 'any' in @Body() with Input DTOs and ensures controllers return Sanitized Response DTOs instead of raw entities.
---

# Full-Lifecycle DTO Sanitizer

Use this skill to ensure 360-degree type safety and data privacy.

## Phase 1: Inbound (Request)

- Replace `@Body() body: any` with a specific class-based DTO (e.g., `CreateUserDto`).
- Add `class-validator` decorators based on usage logic.
- Ensure sensitive fields follow `app-security.md`.

## Phase 2: Outbound (Response)

- Identify methods returning raw Prisma models or `any`.
- Create a `[Resource]ResponseDto` using `@Expose()` for allowed fields and `@Exclude()` for sensitive database fields (id, password, etc.).
- Apply `@UseInterceptors(ClassSerializerInterceptor)` to the controller.
- Wrap return values in `plainToInstance()`.

## Phase 3: Documentation

- Add `@ApiProperty()` to all DTO properties for Swagger/OpenAPI compatibility.
