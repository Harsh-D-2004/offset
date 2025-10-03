## Questions

### How did you design the ID so it’s always the same for the same input?

I used a UUID version 5 which is a SHA-1 hash.It combines a fixed namespace with key fields from the record (like project_name, registry, vintage, quantity). This makes the ID deterministic

### Why did you use an event log instead of updating the record directly?

The event log is a good way to track the state of a record. The original record is never overwritten. One can track state changes and rollback if needed.

### If two people tried to retire the same credit at the same time, what would break?

As i used prisma as ORM and database as postgres , i used I unique constraint on (record_id, state) in Prisma. If two transactions try at the same time to retire the same record, the second transaction will fail.


## Setup

1. Clone repo and create virtual environment
```bash
git clone https://github.com/john-doherty/offset-credit-tracker.git
cd offset-credit-tracker
python -m venv .venv
source .venv/bin/activate
```

2.install requirements
```bash
pip install -r requirements.txt
```

3.Create a .env file in the root directory and add the following
```bash
DATABASE_URL=postgres://<your-db-url>(from prisma or supabase)
```

4. Run prisma commands
```bash
prisma generate
prisma migrate dev --name init
```

4.Run the app
```bash
uvicorn main:app --reload
```

The app will be running on http://127.0.0.1:8000

## Endpoints

### POST /records

Create a new record
method : POST

### POST /records/{id}/retire

Retire a record
method : POST

### GET /records/{id}

Get a record
method : GET