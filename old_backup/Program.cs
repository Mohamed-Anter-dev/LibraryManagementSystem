using LibraryManagementSystem.Contexts;

var builder = WebApplication.CreateBuilder(args);

builder.Services.AddDbContext<LibraryDbContext>();
var app = builder.Build();



app.Run();
