books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": -3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design","quantity": 2}
]

""" 
PHẦN 1: PHÂN TÍCH INPUT / OUTPUT:
    INPUT CỦA BÀI TOÁN LÀ REQUEST CỦA CLIENT LÊN SERVER ĐỂ LẤY DỮ LIỆU
    OUTPUT CỦA BÀI LÀ: DANH SÁCH CÁC CÁC SÁCH SẮP HẾT HÀNG
    ĐIỀU KIỆN ĐỂ XÁC ĐỊNH SÁCH SẮP HẾT HÀNG CHÍNH LÀ KHI SỐ LƯỢNG TỪ 5
    ĐỔ XUỐNG
PHẦN 2: ĐỀ XUẤT 2 GIẢI PHÁP ĐỂ DUYỆT DANH SÁCH VÀ LỌC SÁCH
    + GIẢI PHÁP 1: TA SẼ DÙNG VÒNG LẶP FOR THƯỜNG
    + GIẢI PHÁP 2: TA SẼ DÙNG LIST COMPREHENSION NGẮN GỌN HƠN
PHẦN 3:
    TIÊU CHÍ        VÒNG LẶP FOR            LIST COMPREHENSION
    
    ĐỘ DỄ HIỂU      DỄ HIỂU VÀ              KHÓ HIỂU HƠN VÀ DỄ BỊ
                    VẬN DỤNG TỐT            LỖI HƠN KHI KHÔNG BIẾT XỬ LÝ
    
    ĐỘ NGẮN GỌN     VÒNG LẶP FOR SẼ         SẼ NGẮN VÀ TRÌNH BÀY TƯỜNG MÌNH HƠN
                    DÀI HƠN VÀ TRÌNH BÀY    VỚI CÁCH TRÌNH BÀY RÕ RÀNG CỦA 
                    LÂU HƠN                 FOR
    
    DỄ XỬ LÝ                                SẼ PHỨC TẠP VỚI CÁC XỬ LÝ VÀ
    BẪY DỮ LIỆU     VÒNG FOR SẼ DỄ XỬ LÝ    CẦN MỘT HOẶC NHIỀU LIST MỚI CÓ
                    HƠN VÀ DỄ XỬ LÝ ĐƯỢC    THỂ LỌC ĐƯỢC
                    CÁC BẪY DỮ LIỆU
                    
    DỄ BẢO TRÌ      BẢO TRÌ DỄ HƠN KHI      KHÓ CHỈNH SỬA HƠN KHI CÓ NHIỀU 
                    TA CẦN CHỈNH SỬA BÊN    BIẾN CẦN LỌC VÀ LÀM 
                    TRONG
    
    Ở ĐÂY MÌNH SẼ CHỌN LIST COMPREHENSION VÌ MẶC DÙ ĐỘ PHỨC TẠP CỦA NÓ 
    KHI ĐƯỢC ÁP DỤNG NHƯNG PYTHON LÀ NGÔN NGỮ KHI CODE CÀNG NGẮN THÌ 
    TRÌNH BIÊN DỊCH SẼ DỊCH NHANH HƠN VÀ CŨNG NHƯ TĂNG CÁCH CODE TƯ DUY HƠN
    
PHẦN 4: THIẾT  KẾ CÁC BƯỚC XỬ LÝ:
    1 KHỞI TẠO FASTAPI: BẰNG CÁCH TÍCH HỢP THƯ VIỆN
    2. KHAI BÁO DANH SÁCH BOOKS  
    3. TẠO ENDPOINT VỚI DECORATION APP.GET("books/low-stock")
    4. TA SẼ DUYỆT DANH SÁCH VÀ Ỏ QUA QUANTITY NẾU NHƯ THIẾU TRƯỜNG ĐÓ,
    5. BỎ QUA CÁC QUANTITY ÂM VÀ CHỈ LẤY NHỮNG QUANTITY <= 5 THÔI
    VÀ NẾU KHÔNG CÓ KẾT QUẢ THÌ TRẢ VỀ MESSAGE PHÙ HỢP 
    NẾU CÓ KẾT QUẢ THÌ SẼ TRẢ VỀ DANH SÁCH
"""

from fastapi import FastAPI

app = FastAPI()


def sort_the_books(books):
    the_not_missing_and_under_zero_quantity = [book for book in books if book.get("quantity", None) != None and (book.get("quantity", 0) >= 0 and book.get("quantity", 0) <= 5)]
    the_title = "Không có sách nào sắp hết hàng" if not the_not_missing_and_under_zero_quantity else "Danh sách sách sắp hết hàng"
    return (the_not_missing_and_under_zero_quantity, the_title)

@app.get("/books/low-stock")
def get_the_books_low_stock():
    result, title = sort_the_books(books)
    return{
        "message": title,
        "data": result
    }