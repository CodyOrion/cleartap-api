# Waterplant API

Plants are created with `POST /plants` using a JSON body containing a `name`.
The response includes the generated plant ID.

## Plant readings

Reading endpoints include the plant ID:

- `GET /plants/{plant_id}/readings/{reading_date}`
- `GET /plants/{plant_id}/readings/{reading_type}/{reading_date}`
- `PATCH /plants/{plant_id}/readings/{reading_date}`
- `DELETE /plants/{plant_id}/readings/{reading_date}`

`PATCH /plants/{plant_id}/readings/{reading_date}` creates or updates a reading:

- Returns `201 Created` when it creates a reading for a date that has no reading yet.
- Returns `200 OK` when it updates an existing reading.
- Returns `204 No Content` when clearing a measurement removes the last value and therefore the reading.
- Returns `422 Unprocessable Content` for an empty update, an invalid measurement, or an attempt to clear a reading for a date that does not exist.

Omitted measurements are left unchanged. Sending `null` clears that measurement.