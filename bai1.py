""" 
Lỗi :
Lỗi 1:
delivery_orders[1] = "GE002-UPDATED"
Sai vì sau khi insert(0, "GE000") thì:
['GE000', 'GE001', 'GE002', 'GE003-CANCEL', 'GE004']
GE002 đang ở index 2, không phải index 1.

Lỗi 2:
delivery_orders.remove(3)

Sai vì remove() xóa theo giá trị, trong danh sách không có giá trị 3.

 """
# code 
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]
delivery_orders.append("GE004")
delivery_orders.insert(0, "GE000")
delivery_orders[2] = "GE002-UPDATED"
delivery_orders.remove("GE003-CANCEL")
transferred_order = delivery_orders.pop()
print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)