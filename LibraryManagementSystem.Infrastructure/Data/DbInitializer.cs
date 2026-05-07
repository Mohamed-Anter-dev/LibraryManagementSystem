using LibraryManagementSystem.Core.Entities;
using LibraryManagementSystem.Core.Enums;
using LibraryManagementSystem.Infrastructure.Contexts;
using Microsoft.EntityFrameworkCore;
using System;
using System.Collections.Generic;
using System.Linq;
using System.Threading.Tasks;

namespace LibraryManagementSystem.Infrastructure.Data
{
    public static class DbInitializer
    {
        public static async Task SeedAsync(LibraryDbContext context)
        {
            if (await context.Books.AnyAsync()) return;

            // Seed Authors
            var authors = new List<Author>
            {
                new Author { FirstName = "George", LastName = "Orwell", DateOfBirth = new DateOnly(1903, 6, 25) },
                new Author { FirstName = "J.K.", LastName = "Rowling", DateOfBirth = new DateOnly(1965, 7, 31) },
                new Author { FirstName = "J.R.R.", LastName = "Tolkien", DateOfBirth = new DateOnly(1892, 1, 3) }
            };
            await context.Authors.AddRangeAsync(authors);
            await context.SaveChangesAsync();

            // Seed Categories
            var categories = new List<Category>
            {
                new Category { Title = "Fiction", Description = "Creative and imaginative writing." },
                new Category { Title = "Fantasy", Description = "Magical and supernatural elements." },
                new Category { Title = "Dystopian", Description = "An imagined state or society in which there is great suffering or injustice." }
            };
            await context.Categories.AddRangeAsync(categories);
            await context.SaveChangesAsync();

            // Seed Books
            var books = new List<Book>
            {
                new Book 
                { 
                    Title = "1984", 
                    Price = 15.99m, 
                    PublicationYear = 1949, 
                    TotalCopies = 10, 
                    AvailableCopies = 10,
                    AuthorId = authors[0].Id,
                    CategoryId = categories[2].Id
                },
                new Book 
                { 
                    Title = "Harry Potter and the Sorcerer's Stone", 
                    Price = 19.99m, 
                    PublicationYear = 1997, 
                    TotalCopies = 20, 
                    AvailableCopies = 20,
                    AuthorId = authors[1].Id,
                    CategoryId = categories[1].Id
                },
                new Book 
                { 
                    Title = "The Hobbit", 
                    Price = 12.50m, 
                    PublicationYear = 1937, 
                    TotalCopies = 15, 
                    AvailableCopies = 15,
                    AuthorId = authors[2].Id,
                    CategoryId = categories[1].Id
                }
            };
            await context.Books.AddRangeAsync(books);
            await context.SaveChangesAsync();

            // Seed Members
            var members = new List<Member>
            {
                new Member 
                { 
                    Name = "John Doe", 
                    Email = "john.doe@example.com", 
                    PhoneNumber = "01234567890", 
                    Address = "123 Main St", 
                    MemberShipDate = DateTime.Now, 
                    status = MemberStatus.Active 
                },
                new Member 
                { 
                    Name = "Jane Smith", 
                    Email = "jane.smith@example.com", 
                    PhoneNumber = "01987654321", 
                    Address = "456 Elm St", 
                    MemberShipDate = DateTime.Now, 
                    status = MemberStatus.Active 
                }
            };
            await context.Members.AddRangeAsync(members);
            await context.SaveChangesAsync();
        }
    }
}
