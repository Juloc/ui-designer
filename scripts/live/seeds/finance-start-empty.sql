-- Test case "empty": the account group and one account exist, nothing else (no bookings, balances, contracts, budgets, goals).
delete from category_fill_effects; delete from category_fills; delete from budget_categories; delete from budgets; delete from loan_balances; delete from loans;
delete from bookings; delete from import_runs; delete from bank_accounts; delete from bank_connections; delete from depot_trades; delete from security_prices; delete from securities;
delete from contracts; delete from savings_goals; delete from balances; delete from categories;
delete from accounts where id <> '00000000-0000-7000-8000-000000000201';
