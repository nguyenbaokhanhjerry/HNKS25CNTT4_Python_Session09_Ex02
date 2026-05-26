# Danh sách đơn hàng ban đầu
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
express_orders.append("GE104")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
express_orders.insert(0, "GE100-FAST")

# Sửa mã đơn hàng bị nhập sai
express_orders[1] = "GE102-UPDATED"

# Xóa đơn hàng bị khách hủy
express_orders.pop(3)

# Lấy đơn hàng đầu tiên ra để bắt đầu giao
current_order = express_orders.pop()

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)

# 1. Phân tích lỗi
# Sau khi chạy dòng lệnh dưới đây, danh sách express_orders thay đổi như thế nào?
# express_orders.insert(0, "GE100-FAST")
# -> Vì insert(0, value) sẽ chèn phần tử vào đầu danh sách và đẩy các phần tử cũ sang phải 1 vị trí

# Vì sao dòng sau sửa nhầm đơn hàng "GE101" thay vì sửa "GE102-WRONG"?
# -> Vì sau khi chèn "GE100-FAST" vào đầu danh sách, vị trí các phần tử đã thay đổi

# Sau khi chèn "GE100-FAST" vào đầu danh sách, "GE102-WRONG" đang nằm ở index nào?
# -> index = 2

# Vì sao dòng sau không xóa đúng đơn hàng bị hủy?
# express_orders.pop(3)
# -> Vì pop(index) xóa phần tử theo vị trí

# Nếu muốn xóa đúng đơn hàng "GE103-CANCEL", nên dùng remove() như thế nào?
# -> express_orders.remove("GE103-CANCEL")

# Phương thức pop() không truyền index sẽ lấy phần tử ở đâu trong danh sách?
# -> Phần tử cuối cùng trong danh sách

# Vì sao dòng sau lấy sai đơn hàng đang giao?
# current_order = express_orders.pop()
# -> Vì pop() mặc định lấy phần tử cuối danh sách

# Muốn lấy đơn hàng đầu tiên trong danh sách ra để giao, cần viết lệnh như thế nào?
# -> current_order = express_orders.pop(0)

# Muốn chương trình cho ra kết quả đúng, cần sửa lại những dòng nào?
# -> express_orders[2] = "GE102-UPDATED"
# -> express_orders.remove("GE103-CANCEL")
# -> current_order = express_orders.pop(0)

# 2. Sửa lỗi
# Danh sách đơn hàng ban đầu
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
express_orders.append("GE104")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
express_orders.insert(0, "GE100-FAST")

# Sửa mã đơn hàng bị nhập sai
express_orders[2] = "GE102-UPDATED"

# Xóa đơn hàng bị khách hủy
express_orders.remove("GE103-CANCEL")

# Lấy đơn hàng đầu tiên ra để bắt đầu giao
current_order = express_orders.pop(0)

# Hiển thị kết quả
print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)