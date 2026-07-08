from sqlalchemy.orm import Session
from models import StudentModel
from fastapi import HTTPException, status

def delete_student_service(db: Session, student_id: int):
    # 🔍 Bước 1: Tìm học viên theo student_id để kiểm tra tồn tại
    student = db.query(StudentModel).filter(StudentModel.id == student_id).first()

    # 🪤 Bẫy 1 & Bẫy 2: Nếu không thấy, lập tức quăng lỗi chặn lại
    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Học viên không tồn tại trong hệ thống"
        )

    # ✨ Bước 2: Học viên tồn tại, lưu lại bản sao dữ liệu thuần Python để trả về
    deleted_student_data = {
        "id": student.id,
        "full_name": student.full_name,
        "email": student.email
    }

    try:
        # 🗑️ Bước 3: Thực hiện gọi lệnh xóa Object khỏi Transaction
        db.delete(student)
        
        # 💾 Bẫy 3: Phải commit để đồng bộ lưu thật xuống đĩa cứng MySQL
        db.commit()
        
        return deleted_student_data
    except Exception as e:
        db.rollback() # Hoàn tác an toàn nếu có sự cố nghẽn mạch
        raise e