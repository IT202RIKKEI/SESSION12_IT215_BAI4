# khởi tạo cổng kết nối với database
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

# connect string

DATABASE_URL = "mysql+pymysql://root:01884814110Loc*@localhost:3306/ecommerce_db"

Engine = create_engine(DATABASE_URL)

# thiết lập factory khởi tạo session request databsae
SessionLocal = sessionmaker(
    autoflush=False,
    bind=Engine,
    autocommit=False
)
# thiết lập các class ánh xạ định nghĩa đến database


class Base(DeclarativeBase):
    pass

# thiếp lập vòng đời cho request Session


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
