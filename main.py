from fastapi import FastAPI
from prisma import Prisma
from models.record_model import RecordCreate , RecordResponse
from models.event_model import Event
from service.record_service import generate_uuid
from fastapi.responses import JSONResponse

app = FastAPI()
db = Prisma()


@app.on_event("startup")
async def startup():
    await db.connect()


@app.on_event("shutdown")
async def shutdown():
    await db.disconnect()


@app.post("/records")
async def create_record(record: RecordCreate):
    id = generate_uuid(record)

    existing_count = await db.record.count(where={"id": id})

    if existing_count > 0:
        return JSONResponse(
            status_code=409, content={"message": "Record already exists", "id": id}
        )

    try:
        async with db.tx() as transaction:

            await transaction.record.create(
                data={
                    "id": id,
                    "project_name": record.project_name,
                    "registry": record.registry,
                    "vintage": record.vintage,
                    "quantity": record.quantity,
                    "serial_number": record.serial_number,
                }
            )

            await transaction.event.create(
                data={
                    "state": "pending",
                    "record_id": id,
                }
            )

        return JSONResponse(
            status_code=201, content={"message": "Record created", "id": id}
        )

    except Exception as e:
        return JSONResponse(status_code=500, content={"message": str(e)})


@app.post("/records/{id}/retire")
async def retire_record(id : str):
    try:
        async with db.tx() as transaction:
            record = await transaction.record.find_unique(where={"id": id})

            print(record)

            if record is None:
                return JSONResponse(status_code=404, content={"message": "Record not found"})
            
            old_rec = await transaction.event.find_first(where={"record_id": id , "state": "retired"})
            
            if old_rec is not None:
                return JSONResponse(status_code=409, content={"message": "Record already retired" , "id": id})
            
            await transaction.event.create(
                data={
                    "state": "retired",
                    "record_id": id,
                }
            )
        return JSONResponse(status_code=200, content={"message": "Record retired" , "id": id})
    except Exception as e:
        return JSONResponse(status_code=500, content={"message": str(e)})


@app.get("/records/{id}")
async def get_record(id : str):
    try:

        async with db.tx() as transaction:
            record = await transaction.record.find_unique(where={"id": id})

            if record is None:
                return JSONResponse(status_code=404, content={"message": "Record not found"})
            
            events = await transaction.event.find_many(where={"record_id": id})

            if events is None:
                events = []
            
            ret_record = RecordResponse(
                id=record.id,
                project_name=record.project_name,
                registry=record.registry,
                vintage=record.vintage,
                quantity=record.quantity,
                serial_number=record.serial_number,
                event=[Event(**e.__dict__) for e in events]
            )

            return ret_record
    except Exception as e:
        return JSONResponse(status_code=500, content={"message": str(e)})