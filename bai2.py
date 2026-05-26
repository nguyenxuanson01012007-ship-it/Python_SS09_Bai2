""" 
1. Sau khi insert:
['GE100-FAST', 'GE101', 'GE102-WRONG', 'GE103-CANCEL', 'GE104']

2. Vì sau khi insert, "GE101" nằm ở index 1.

3. "GE102-WRONG" ở index 2.

4. pop(3) xóa theo vị trí, không theo giá trị.

5. Đúng: express_orders.remove("GE103-CANCEL")

6. pop() không truyền index sẽ lấy phần tử cuối.

7. Vì pop() đã lấy "GE104" thay vì đơn đầu tiên.

8. Đúng: current_order = express_orders.pop(0)

9. Cần sửa:
express_orders[2] = "GE102-UPDATED"
express_orders.remove("GE103-CANCEL")
current_order = express_orders.pop(0)

 """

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

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)