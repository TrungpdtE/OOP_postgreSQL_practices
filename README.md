````markdown
# OOP + PostgreSQL Practice: Supermarket Management

## Mình đang làm bài toán nào? 
Mình đang quản lí thực thể nào?

Ở đây chính là HÀNG HOÁ thì mỗi hàng hoá có:
- Tên  
- Loại  
- Giá  
- Số lượng  

### = Tạo model trước

```python
@dataclass
class Product:
    name: str
    category: str   
    price: float
    quantity: int
````

---

## Bước 1: Xác định dữ liệu cần lưu

Người dùng muốn làm gì với dữ liệu?

Người quản lí siêu thị cần các thao tác gì?
Thường là CRUD -> Create, Read, Update, Delete

Cụ thể:

* Thêm hàng hoá
* Xem danh sách
* Tìm hàng hoá theo ID
* Cập nhật SP theo ID
* Xoá SP theo ID

hm, vậy là sẽ có:

```python
add_product()
show_products()
find_product()
update_product()
delete_product()
```

---

## Bước 2: Liệt kê hành động của hệ thống

Dữ liệu sẽ nằm ở đâu?

* Lưu vào RAM
* File txt
* JSON
* Database

Tất nhiên chúng ta đang muốn lưu database PostgreSQL rồi
-> Cần xây dựng 1 nơi tương tác giao tiếp với PostgreSQL local

Lúc này ta nghĩ tới là cần tạo:

```python
class SupermarketDB:
    pass
```

---

## Bước 3: Xác định nơi lưu dữ liệu

Database sẽ cần bảng gì?

Từ Product ta suy ngược ra bảng:

```
Product
    |
    +-- id
    +-- name
    +-- category
    +-- price
    +-- quantity
```

### SQL cần để làm nó:

```sql
CREATE TABLE products(
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    category VARCHAR(100),
    price NUMERIC(12,2),
    quantity INT
)
```

---

## Bước 4: Thiết kế bảng từ object - đối tượng

Kết nối database:

Muốn tạo bảng thì phải kết nối PostgreSQL trước:

```python
conn = psycopg2.connect(...)
cursor = conn.cursor()
```

KHÔNG ĐƯỢC viết SQL trước -> dễ lỗi, sửa, lại lỗi

Tư duy đúng:

* Mình có database chưa?
* Mình kết nối được chưa?

---

## CRUD Functions

1. "Thêm hàng hoá thì SQL là gì?"

```sql
INSERT INTO products ...
```

```python
def add_products():
    pass
```

---

2. "Xem danh sách hàng hoá thì SQL là gì?"

```sql
SELECT * FROM products
```

```python
def show_products():
    pass
```

---

3. "Tìm sản phẩm thì SQL là gì?"

```sql
SELECT ...
WHERE id = ?
```

```python
def find_products():
    pass
```

---

4. "Cập nhật 1 sản phẩm"

```sql
UPDATE products
SET ...
WHERE id = ?
```

```python
def update_products():
    pass
```

---

5. "Xoá 1 sản phẩm"

```sql
DELETE FROM products
WHERE id = ?
```

```python
def delete_products():
    pass
```

---

## Bước 5: Mapping chức năng ↔ SQL

Mỗi chức năng người dùng => tương ứng 1 câu lệnh SQL

---

## Tư duy làm menu

KHÔNG nên viết menu trước:

```python
while True:
    pass
```

Rồi mới nghĩ chức năng.

Làm ngược lại:

1. Product
2. Database
3. CRUD
4. Test CRUD
5. Menu

Menu chỉ là bước cuối:

```python
while True:
    db.add_products()
    db.show_products()
    db.delete_products()
```

---

## Tư duy tổng quát OOP + DATABASE

Khi gặp 1 đề mới:

Ví dụ:

* Quản lí sinh viên
* Quản lí thư viện

Đừng code ngay, hãy nghĩ:

1. Đối tượng là gì?

   * Student
   * Book
   * Product

2. Thuộc tính là gì?

3. Người dùng làm gì?

   * CRUD

4. Bảng SQL ra sao?

5. Class Database cần gì?

6. Menu gọi các hàm

---

## Sơ đồ tư duy tổng quát

```
Product
    |
    +-- name
    +-- category
    +-- price
    +-- quantity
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
    +-- add_product()
    +-- show_products()
    +-- find_product()
    +-- update_product()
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
```
