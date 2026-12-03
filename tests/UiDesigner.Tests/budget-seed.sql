-- Rows for the page budget test (PageBudgetTests): run once, before the pages are asked, with the id of the test person as $1.
-- The designer keeps no data of its own, so there is nothing to seed; the statement only keeps the parameter in use.
select $1::uuid;
