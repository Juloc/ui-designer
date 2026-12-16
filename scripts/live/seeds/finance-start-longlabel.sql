-- Test case "long label" (applied after the app's walkthrough seed): very long names, one of them without a space. Made-up text only.
update accounts set name = 'Gemeinsames Haushaltskonto der Familie Beispiel für laufende Ausgaben und Rücklagen des Jahres' where id = '00000000-0000-7000-8000-000000000201';
update accounts set name = 'Verwaltungsgesellschaftsvermögensanlagekonto_ohne_Leerzeichen_Beispiel' where id = '00000000-0000-7000-8000-000000000202';
update categories set name = 'Lebensmittel, Getränke und Haushaltswaren des täglichen Bedarfs aus dem Supermarkt' where id = '00000000-0000-7000-8000-000000000401';
update budgets set name = 'Lebensmittel, Getränke und Haushaltswaren des täglichen Bedarfs aus dem Supermarkt' where id = '00000000-0000-7000-8000-000000000a01';
update contracts set name = 'Fitnessstudio-Mitgliedschaft mit Sauna, Kursen und Getränkeflatrate Beispiel', match_text = 'Fitness Beispiel lang' where name = 'Fitness Beispiel';
update bookings set counterparty = 'Bäckerei und Konditorei Beispiel Inhaber Maximilian Musterhausen-Beispieldorf GmbH & Co. KG', counterparty_norm = upper('Bäckerei und Konditorei Beispiel Inhaber Maximilian Musterhausen-Beispieldorf GmbH & Co. KG') where key in ('walks3', 'walks5');
update bookings set counterparty = 'ZahlungsempfaengerohnejedeleerstelleundmitsehrvielenZeichenimNamenBeispiel', counterparty_norm = upper('ZahlungsempfaengerohnejedeleerstelleundmitsehrvielenZeichenimNamenBeispiel') where key = 'walks7';
