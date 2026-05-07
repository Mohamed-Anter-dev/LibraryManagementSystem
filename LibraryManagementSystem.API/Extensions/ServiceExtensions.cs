using LibraryManagementSystem.Core.Interfaces;
using LibraryManagementSystem.Infrastructure.Repositories;
using LibraryManagementSystem.Services.Implementations;
using Microsoft.Extensions.DependencyInjection;

namespace LibraryManagementSystem.API.Extensions
{
    public static class ServiceExtensions
    {
        public static void AddApplicationServices(this IServiceCollection services)
        {
            services.AddScoped(typeof(IGenericRepository<>), typeof(GenericRepository<>));
            services.AddScoped<IUnitOfWork, UnitOfWork>();
            services.AddScoped<ILoanService, LoanService>();
        }
    }
}
