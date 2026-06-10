'''
Mình đang làm bài toán nào? 
Mình đang quảng lí thực thể nào?

Ở đây chính là HÀNG HOÁ thì mỗi hàng hoá có:
    Tên
    Loại
    Giá
    Số lượng
    
= Tạo model trước
'''
@dataclass
class Product:
    name:str
    category:str   
    price:float
    quantity:int
'''
Bước 1:
Cần xác định dữ liệu cần lưu
'''

'''
Người dùng muốn làm gì với dữ liệu?

Người quản lí siêu thị cần các thao tác gì?
Thường là CRUD -> Create, Read, Update, Delete
Cụ thể:
Thêm hàng hoá, Xem danh sách, 
Tìm hàng hoá theo ID, Cập nhật SP theo ID, Xoá SP theo ID
hm, vậy là sẽ có:
add_product()
show_products()
find_product()
update_product()
delete_product()



Bước 2:
Liệt kê các hành động của hệ thống

Dữ liệu sẽ nằm ở đâu?
bây giờ ta nghĩ rằng sẽ có thể có:
Lưu vào RAM
File txt
Json?
Database?

Tất nhiên chúng ta đang muốn lưu database postgres rồi
-> Cần xây dựng 1 nơi tương tác giao tiếp với PostgresSQL local

Lúc này ta nghĩ tới là cần tạo:
class SupermarketDB:

Bước 3: xác định nơi lưu dữ liệu 
Database sẽ cần bảng gì?
Từ Product ta suy ngược ra bảng:
Product
    |
    +-- id
    +-- name
    +-- category
    +-- price
    +-- quantity
    
=> SQL cần để làm nó:
CREATE TABLE products(
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    category VARCHAR(100),
    price NUMERIC(12,2),
    quantity INT
)

Bước 4: Ta thiết kế bảng từ object - đối tượng 

Kết nối database
Lúc này ta ngẫm rằng:
Muốn tạo bảng thì phải kết nối PostgresSQL trước á
kết nối sao?
conn -> connection
conn = psycopg2.connect(...)
cursor=conn.cursor()
KHÔNG ĐƯỢC Viết SQL trước -> lỗi, sửa, lại lỗi

tư duy đúng phải là 
Mình có database chưa?
Mình kết nối được chưa?
'''

'''
Tiếp đến ta đi viết từng chức năng CRUD:
Ta tự hỏi 
1. "Thêm hàng hoá thì SQL là gì?"
INSERT INTO products .....
=> ta cần tạo 1 hàm add_products(): def add_products():

2. "Xem danh sách hàng hoá thì SQL là gì?"
SELECT * FROM products
=> Ta cần tạo 1 hàm show_products(): def show_products():

3. "Tìm sản phẩm thì SQL là gì?"
SELECT ....
WHERE id=?
=> Ta cần tạo 1 hàm find_products():

4. "Cập nhật 1 sản phẩm ta cần xài hàm gì?"
UPDATE products
SET ....
WHERE id=?
=> Ta cần tạo 1 hàm update_products(): def update_products():

5. "Xoá 1 sản phẩm ta càn xài hàm gì?"
DELETE FROM products
WHERE id=?

Bước 5: Mỗi chức năng người dùng => Tương ứng 1 câu lệnh sql á
'''

'''
Sau khi tìm hiểu và vạch ra các chức năng thì tất nhiên ở bước tới sẽ là
đi build cái menu

KHÔNG NÊN viết menu trước:
while True:
rồi mới nghĩ chức năng mà hãy
làm ngược lại:
1.product
2.database
3.CRUD
4.Test CRUD
5.Menu
Menu là bước cuối cùng
While True:

nó chỉ đóng vai trò là đi gọi lại các hàm chức năng
db.add_products()
db.show_products()
db.delete_pruducts()
'''

'''
Tư duy tổng quát cho các bài OOP + DATABASE

Khi gặp 1 đề mới
ví dụ: QUẢN LÍ SINH VIÊN 
hoặc: Quản lí thư viện

đừng code ngay mà nên nghĩ rằng:
1. Đối tượng bài toán là gì?
    Student
    Book
    Product
2. Thuộc tính là gì?
3. Người dùng làm gì?
    CRUD
4. Bảng SQL ra sap?
5. Class DATABSE (nếu có) cần làm gì?
6. Menu gọi các hàm đó

sơ đồ tư duy:
Product
    |
    +-- name
    +-- category
    +-- price
    +-- quantity
    
    |
    |
    v

PostgreSQL
    |
    +-- products table
    
    |
    v
    
SupermarketDB
    |
    +-- create_table()
    +-- add product()
    +-- show_products()
    +-- find_product()
    +--update_pruduct()
    +-- delete_product()
    
    |
    v

Menu
    |
    +-- 1 Add
    +-- 2 Show
    +-- 3 Find
    +-- 4 Update
    +-- 5 Delete
'''