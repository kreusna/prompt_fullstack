# Context: NestJS & TypeScript Best Practices

When modifying or generating code for this project, adhere to these strict architectural and coding standards:

## 1. Zero "any" Policy

- **Strict Typing:** Never use the any type for request bodies, query parameters, or service returns.

- **DTO Enforcement:** Every @Body() in a controller must have a corresponding class-based DTO.

- **Return Types:** All controller and service methods must have explicit return types (e.g., Promise<UserEntity>).

## 2. DTO Standards

- **Validation:** Use class-validator decorators on all DTO properties (e.g., @IsString(), @IsUUID(), @IsOptional()).

- **Transformation:** Use class-transformer if data needs to be coerced (e.g., @Type(() => Number)).

- **Naming:** Use PascalCase for classes and camelCase for properties. Suffix classes with Dto (e.g., UpdateProfileDto).

- **File Location:** Store DTOs in a dto/ folder within their respective module.

## 3. Dependency Injection & Architecture

- **Constructor Injection:** Always use private readonly constructor parameters for dependency injection.

- **Decoupling:** Business logic belongs in Services, never in Controllers.

- **Async/Await:** Prefer async/await over raw Promises or Observables unless dealing with microservices/streams.

## 4. API Documentation

- **Swagger:** Include @ApiProperty() decorators in DTOs and @ApiOperation() in controllers to maintain up-to-date documentation.
