from fastapi import FastAPI, Depends, status, Request
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from models import Base
import service as sv

DATABASE_URL = "mysql+pymysql://root:password@localhost:3306/school_db"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

app = FastAPI(title="Hệ thống Quản lý Học viên")
Base.metadata.create_all(bind=engine)

# Hàm Dependency cung cấp Database Session


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()  # Giải phóng kết nối an toàn

# 🚀 API Endpoint điều hướng xử lý xóa học viên


@app.delete("/students/{student_id}", status_code=status.HTTP_200_OK)
async def delete_student_route(student_id: int, db: Session = Depends(get_db)):
    # Router đóng vai trò chuyển tiếp dữ liệu xuống thẳng tầng Service xử lý
    result = sv.delete_student_service(db=db, student_id=student_id)

    return {
        "message": "Xóa học viên thành công",
        "data": result
    }


# 1. Bảng so sánh chi tiết các giải phápTiêu chí so sánhGiải pháp 1: SELECT trước, DELETE sauGiải pháp 2: DELETE trực tiếp qua câu lệnhĐộ dễ hiểuRất cao, luồng đi tuần tự rõ ràng.Trung bình, cần hiểu cách chạy query trực tiếp.Số lượng code cần viếtNhiều hơn 2 - 3 dòng code.Ngắn gọn hơn, viết gộp được trong 1 câu lệnh.Khả năng kiểm soát lỗiTuyệt đối, chủ động kiểm tra thực thể có tồn tại hay không trước khi xóa.Thấp hơn, MySQL thực thi xong mới biết có bao nhiêu dòng bị ảnh hưởng.Có kiểm tra học viên tồn tại?Có, thông qua bước SELECT điều kiện.Không lấy dữ liệu lên trước, chỉ dựa vào số lượng dòng bị xóa để đoán.Mức độ phù hợp với ORMHoàn hảo, tận dụng tối đa cơ chế quản lý trạng thái Object của SQLAlchemy.Thấp, nó bỏ qua vòng đời Object trên RAM của ORM và tác động thẳng xuống DB.Khả năng tách logic vào ServiceCực kỳ dễ dàng và sạch sẽ.Có thể làm được nhưng khó bóc tách dữ liệu cũ để trả về.
