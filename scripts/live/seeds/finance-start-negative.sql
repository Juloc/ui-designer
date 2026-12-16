-- Test case "high negative balance": every account far below zero, the month's spending far above the income. Made-up numbers only.
update balances set amount = -48210.77 where account_id = '00000000-0000-7000-8000-000000000201';
update balances set amount = -12950.00 where account_id = '00000000-0000-7000-8000-000000000202';
update balances set amount = -9312.45 where account_id = '00000000-0000-7000-8000-000000000203';
update bookings set amount = -7420.55 where key = 'walks2';
update bookings set amount = -3188.10 where key = 'walks4';
