from fastapi import FastAPI,HTTPException,status
from pydantic import BaseModel, Field
from datetime import datetime

app = FastAPI()

tickets_db = [
    {"id": 1, "movie_name": "Doctor Strange 3", "room_code": "IMAX-01", "quantity": 2, "status": "confirmed", "created_at": "2026-07-01T19:00:00Z"},
    {"id": 2, "movie_name": "Avatar 3", "room_code": "PREMIUM-02", "quantity": 1, "status": "confirmed", "created_at": "2026-07-01T20:15:00Z"}
]

@app.get("/tickets")
def display_tickets():
    return {
        "statusCode": 200,
        "message": "Lấy danh sách vé thành công!",
        "data": tickets_db,
        "error": "null",
        "timestamp": "2026-07-01T11:10:00Z",
        "path": "/tickets"
    }

class Ticket(BaseModel):
    movie_name: str = Field(...)
    room_code: str = Field(...)
    quantity: int = Field(...,ge = 1,le = 10)

@app.post("/tickets")
def add_ticket(ticket :  Ticket):
    for i in tickets_db:
        if i["movie_name"] == ticket.movie_name and i["room_code"] == ticket.room_code:
            raise HTTPException(
                detail = {
                    "statusCode": 400,
                    "message": "Lỗi: Vé xem phim tại phòng chiếu này đã được đặt!",
                    "data": "null",
                    "error": "ERR-CINE-01: Ticket conflict for movie and room combination.",
                    "timestamp": datetime.now().isoformat(),
                    "path": "/tickets"
                }
            )
    new_id = len(tickets_db) + 1
    ticket_lst = {
        "id": new_id, 
        "movie_name": ticket.movie_name, 
        "room_code": ticket.room_code, 
        "quantity": ticket.quantity, 
        "status": "confirmed", 
        "created_at": datetime.now().isoformat()
    }
    tickets_db.append(ticket_lst)
    return {
        "statusCode": 201,
        "message": "Đặt vé thành công!",
        "data": ticket_lst,
        "error": "null",
        "timestamp": "2026-07-01T11:11:00Z",
        "path": "/tickets"
    }



    
        