# 📚 Library Management System

A structured backend system built with **.NET / ASP.NET Core** and **SQL Server** to manage books, categories, authors, members, loans, and fines efficiently.

---

## 🧭 Overview

The **Library Management System (LMS)** provides:

- Organized catalog of books grouped by categories and authors
- Member registration and account management
- Automated book borrowing and returning workflow
- Fine calculation for overdue or damaged items

### System Behavior

| Scenario | Behavior |
|---|---|
| Member searches for a book | Search by title, author, or category |
| Member borrows a book | System assigns a due date (14 days from loan date) |
| Book returned on time | No fine applied |
| Book returned late or damaged | Fine automatically calculated and issued |
| Fine left unpaid | Member account status set to `Suspended` |

---

## 🗂️ Entities

### 📖 Book
Represents a book in the library.

| Attribute | Type | Description |
|---|---|---|
| `Id` | int | Unique identifier |
| `Title` | varchar(50) | Title of the book |
| `Price` | decimal(6,2) | Book price |
| `PublicationYear` | int | Year of publication (1950 → current year) |
| `AvailableCopies` | int | Currently available copies (≤ TotalCopies) |
| `TotalCopies` | int | Total copies owned by the library |

**Relationships:** One Book → One Author · One Book → One Category · One Book → Many Loans

---

### 🏷️ Category
Represents a classification group for books.

| Attribute | Type | Description |
|---|---|---|
| `Id` | int | Unique identifier |
| `Title` | varchar(50) | Category name |
| `Description` | varchar(100) | Category details |

**Relationships:** One Category → Many Books

---

### ✍️ Author
Represents a writer of one or more books.

| Attribute | Type | Description |
|---|---|---|
| `Id` | int | Unique identifier |
| `FirstName` | varchar(20) | First name |
| `LastName` | varchar(20) | Last name |
| `DateOfBirth` | date | Date of birth |

**Relationships:** One Author → Many Books

---

### 👤 Member
Represents a registered library member.

| Attribute | Type | Description |
|---|---|---|
| `Id` | int | Unique identifier |
| `Name` | varchar(50) | Full name |
| `Email` | varchar(100) | Valid email address |
| `PhoneNumber` | varchar(11) | Egyptian phone number format |
| `Address` | varchar(100) | Home address |
| `MembershipDate` | date | Defaults to insertion date |
| `Status` | enum | `Active` or `Suspended` (stored as label) |

**Relationships:** One Member → Many Loans

---

### 📋 Loan
Represents a borrowing/returning transaction.

| Attribute | Type | Description |
|---|---|---|
| `Id` | int | Unique identifier |
| `LoanDate` | date | Date book was borrowed (defaults to insertion date) |
| `DueDate` | date | Expected return date |
| `ReturnDate` | date | Actual return date |
| `Status` | enum | `Borrowed`, `Returned`, or `Overdue` (stored as label) |

**Relationships:** One Loan → One Member · One Loan → One Book · One Loan → One Fine (if overdue)

---

### 💸 Fine
Represents a monetary charge for overdue or damaged books.

| Attribute | Type | Description |
|---|---|---|
| `Id` | int | Unique identifier |
| `Amount` | decimal(6,2) | Fine amount |
| `IssuedDate` | date | Date fine was issued (defaults to insertion date) |
| `PaidDate` | date | Date fine was paid |
| `Status` | enum | `Pending` or `Paid` (stored as label) |

**Relationships:** One Fine → One Loan

---

## 🗃️ Database

The system uses **SQL Server** with **Entity Framework Core** for data access and model configuration.

### Model Configurations Summary

| Entity | Property | Constraint |
|---|---|---|
| Book | Title | `varchar(50)` |
| Book | Price | `decimal(6,2)` |
| Book | PublicationYear | Range: 1950 → current year |
| Book | AvailableCopies | Must be ≤ `TotalCopies` |
| Category | Title | `varchar(50)` |
| Category | Description | `varchar(100)` |
| Author | FirstName / LastName | `varchar(20)` |
| Member | Name | `varchar(50)` |
| Member | Email | `varchar(100)` + valid format |
| Member | PhoneNumber | `varchar(11)` + Egyptian format |
| Member | Address | `varchar(100)` |
| Member | Status | Stored as label string |
| Loan | Status | Stored as label string |
| Fine | Amount | `decimal(6,2)` |
| Fine | Status | Stored as label string |

---
## 🔍 Sample Queries

1. Retrieve book title, category title, and author's full name for all books with price greater than 300.
2. Retrieve all authors along with their books (if any exist).
3. Process a loan — Member `#1` borrows Book `#2` and plans to return it after 5 days.
4. Process a return — Member `#1` returns the book after 10 days (triggers fine calculation).
5. Retrieve all members who currently have active loans (not yet returned).

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend Framework | ASP.NET Core |
| Language | C# |
| ORM | Entity Framework Core |
| Database | SQL Server |
| API Documentation | Swagger / OpenAPI |
| Version Control | Git & GitHub |

---

## 🚀 Getting Started

### Prerequisites

- [.NET 10 SDK]
- SQL Server (local or remote instance)
- Visual Studio / VS Code

## 👤 Author

**Mohamed Anter**
- GitHub: [@Mohamed-Anter-dev](https://github.com/Mohamed-Anter-dev)
- LinkedIn: [mohamed-anter-3a6524349](https://www.linkedin.com/in/mohamed-anter-3a6524349)
- Email: mohamedanter.dev@gmail.com
