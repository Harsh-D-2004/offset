-- CreateEnum
CREATE TYPE "RecordState" AS ENUM ('pending', 'retired', 'completed');

-- CreateTable
CREATE TABLE "Record" (
    "id" TEXT NOT NULL,
    "project_name" TEXT NOT NULL,
    "registry" TEXT NOT NULL,
    "vintage" INTEGER NOT NULL,
    "quantity" INTEGER NOT NULL,
    "serial_number" TEXT NOT NULL,

    CONSTRAINT "Record_pkey" PRIMARY KEY ("id")
);

-- CreateTable
CREATE TABLE "Event" (
    "id" SERIAL NOT NULL,
    "state" "RecordState" NOT NULL DEFAULT 'pending',
    "timestamp" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "record_id" TEXT NOT NULL,

    CONSTRAINT "Event_pkey" PRIMARY KEY ("id")
);

-- CreateIndex
CREATE UNIQUE INDEX "Record_serial_number_key" ON "Record"("serial_number");

-- AddForeignKey
ALTER TABLE "Event" ADD CONSTRAINT "Event_record_id_fkey" FOREIGN KEY ("record_id") REFERENCES "Record"("id") ON DELETE RESTRICT ON UPDATE CASCADE;
