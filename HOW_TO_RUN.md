# 📖 How to Run and Use the Library Management System

Welcome! This guide will help you get the system up and running on your local machine and show you how to interact with the API.

---

## 🚀 1. Prerequisites
- **.NET 10 SDK** (Project targets `net10.0`)
- **SQLite** (Installed automatically via NuGet)

---

## 🏗️ 2. Setting Up the Database
The project is configured to use **SQLite** for a seamless local experience.
1. Open your terminal in the root directory.
2. Run the following command to initialize the database:
   ```bash
   dotnet tool run dotnet-ef database update --project LibraryManagementSystem.Infrastructure --startup-project LibraryManagementSystem.API
   ```
   *Note: This creates a file named `library.db` in the API folder.*

---

## 🏃 3. Running the Project
1. Navigate to the API project folder or stay in the root:
   ```bash
   dotnet run --project LibraryManagementSystem.API/LibraryManagementSystem.API.csproj
   ```
2. The API will start listening (typically at `http://localhost:5130`).

---

## 🛠️ 4. Using the API (Swagger)
1. Once the project is running, open your browser and go to:
   **`http://localhost:5130/swagger/index.html`**
2. You will see two versions:
   - **V1:** Standard library endpoints.
   - **V2:** Enhanced `Books` endpoint.

### 🔐 How to Authenticate
Many endpoints require a JWT token.
1. Locate the **`Auth`** section in Swagger.
2. Use the `/api/Auth/register` endpoint to create a new user.
3. Use the `/api/Auth/login` endpoint with your credentials.
4. Copy the `token` from the response.
5. Click the **"Authorize"** button at the top of the Swagger page.
6. Type `Bearer ` followed by your token (e.g., `Bearer eyJhbG...`) and click **Authorize**.

---

## 🧪 5. Running Tests
To ensure everything is working correctly, you can run the automated test suite:
```bash
dotnet test
```

---

## 📁 6. Project Structure
- **API:** Controllers, Versioning, and Middleware.
- **Services:** Core business logic (Loan/Return/Fine calculations).
- **Infrastructure:** Data access, SQLite configuration, and Repositories.
- **Core:** Entities, DTOs, and Interfaces.
