"""
1.
Lỗi: Dùng .one().
Edge Case: Nếu order_id = 999 không có trong database thì chương trình báo lỗi 500.
Khắc phục: Dùng .first(), sau đó kiểm tra nếu order == None thì trả về HTTPException(status_code=404).
"""
from fastapi import FastAPI, HTTPException, status
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "mysql+pymysql://root:password@localhost:3306/ecommerce_db"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

class OrderModel(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True)
    customer_name = Column(String(100))
    total_price = Column(Integer)

app = FastAPI()

@app.get("/orders/{order_id}")
def get_order_detail(order_id: int):
    db = SessionLocal()

    try:
        # Thay .one() bằng .first()
        order = db.query(OrderModel).filter(OrderModel.id == order_id).first()

        if order is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Không tìm thấy đơn hàng"
            )

        return {
            "id": order.id,
            "customer": order.customer_name,
            "total_price": order.total_price
        }

    finally:
        db.close()