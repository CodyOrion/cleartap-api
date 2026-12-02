# Waterplant API

## PATCH reading status codes

`PATCH /readings/{reading_date}` creates or updates a reading:

- Returns `201 Created` when it creates a reading for a date that has no reading yet.
- Returns `200 OK` when it updates an existing reading.
- Returns `204 No Content` when clearing a measurement removes the last value and therefore the reading.
- Returns `422 Unprocessable Content` for an empty update, an invalid measurement, or an attempt to clear a reading for a date that does not exist.

Omitted measurements are left unchanged. Sending `null` clears that measurement.
