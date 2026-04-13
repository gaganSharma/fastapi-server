# Project Architecture: Service Pattern

This project implements a **Service Pattern** architecture using FastAPI. The architecture is divided into three main layers to ensure separation of concerns, maintainability, and testability.

## Layers

### 1. Presentation Layer (API)
- **Location**: `app/api/`
- **Responsibility**: Handles HTTP requests, input validation (via Schemas), and returning HTTP responses.
- **Components**: FastAPI Routers, Endpoints, and Dependencies.

### 2. Control Layer (Service)
- **Location**: `app/services/`
- **Responsibility**: Contains the core business logic. It orchestrates operations between the Presentation layer and the Storage layer.
- **Components**: Service classes and business rules.

### 3. Storage Layer (Repository)
- **Location**: `app/repositories/`
- **Responsibility**: Manages data access. It abstracts the underlying storage mechanism (Database, In-memory, File system).
- **Components**: Repository classes.

## Data Flow
1. **Request**: `Client` -> `API Endpoint`
2. **Validation**: `API Endpoint` validates input using `Pydantic Schemas`.
3. **Logic**: `API Endpoint` calls the appropriate `Service`.
4. **Data Access**: `Service` calls a `Repository` to fetch or save data.
5. **Response**: `Service` returns data to the `API Endpoint`, which returns an HTTP response to the `Client`.

## How to Run
```bash
.\venv\Scripts\python.exe -m app.main
```
The API will be available at `http://localhost:8000`.
Swagger documentation is available at `http://localhost:8000/docs`.
