# Working here

- A change to the database is a new file in `db/migrations/`, numbered on. Files that are there already are not edited
- Tables are closed. The page reads and writes through functions (`security definer`, `search_path = ''`), named after what a person does: `book`, `cancel_booking`
- The person acting is `auth.uid()`, never a parameter
- Errors are sentences that the page can show as they are
- The office is in Seoul. Times are stored as `timestamptz`; the opening hours of a room are local time
- Page and help texts: short, friendly, no technical words
