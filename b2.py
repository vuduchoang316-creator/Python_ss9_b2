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

# Sau khi chạy dòng lệnh dưới đây, danh sách express_orders thay đổi như thế nào?
# express_orders.insert(0, "GE100-FAST")
# sau khi chạy lệnh dưới thì danh sách sẽ thêm vào một mã đơn hàng  à vị trí indexx trong danh sách bị thay đổi .


# Vì sao dòng sau sửa nhầm đơn hàng "GE101" thay vì sửa "GE102-WRONG"?
# express_orders[1] = "GE102-UPDATED"
# Bởi vì trước đó đã thêm một sản phầm vào vị trí đầu tiên rồi nên index sẽ bị thay đổi => index 1 là GE001 chu2ws không phải GE102 
# sau khi chèn giá trị kia vào thì vị trí index của GE102 là 2 

# Vì sao dòng sau không xóa đúng đơn hàng bị hủy?
# express_orders.pop(3)

# vì hiện tại cái đơn hàng muốn hủy đã ở một vị trí khác 3 chu3ws không phải vị trí 3 nên đơn vẫn còn xuất hiện 

# Nếu muốn xóa đúng đơn hàng "GE103-CANCEL", nên dùng remove() như thế nào?
# Phương thức pop() không truyền index sẽ lấy phần tử ở đâu trong danh sách?

#  Nếu muốn xóa đunhs đơn hàng bằng remove thì chỉ cần remove("GE103-CANCEL") là sẽ xóa

# pop() khi không truyêng chỉ số thì sễ mặc định lấy vị trí đầu tiên từ phải sang trái .

# Vì sao dòng sau lấy sai đơn hàng đang giao?
# current_order = express_orders.pop()

# vì pop() chưa truyền chỉ số nên dẫn tới đơn được lấy ra là vị trí cuối cùng trong list 

# Danh sách đơn hàng ban đầu
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
express_orders.append("GE104")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
express_orders.insert(0, "GE100-FAST")

# Sửa mã đơn hàng bị nhập sai
express_orders[2] = "GE102-UPDATED"

# Xóa đơn hàng bị khách hủy
express_orders.pop(3)

# Lấy đơn hàng đầu tiên ra để bắt đầu giao
current_order = express_orders.pop(0)

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)

