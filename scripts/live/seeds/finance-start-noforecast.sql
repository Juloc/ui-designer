-- Test case "missing forecast": no account has a stand (balance), so the app has no start figure to forecast from: the "Bis Monatsende" line and the Ausblick link are missing. Made-up data only.
delete from balances;
