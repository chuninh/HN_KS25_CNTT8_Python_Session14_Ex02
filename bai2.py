"""
1.Biến total_points là biến toàn cục 

2.lỗi: UnboundLocalError: local variable 'total_points' referenced before assignment là vì tại dòng: total_points = total_points + points_earned

 Python lại coi total_points bên trong hàm là biến cục bộ vì trong hàm có phép gán: total_points =

3.Nếu chúng ta chỉ muốn đọc (print) biến total_points bên trong hàm thay vì thay đổi (gán) nó thì chương trình ko lỗi 

4.Sử dụng từ khóa:global
    def add_reward_points(points_earned):
        global total_points
        total_points = total_points + points_earned

5.Thay vì thay đổi biến toàn cục trực tiếp, hàm nên nhận:
    Tổng điểm hiện tại
    Số điểm mới được cộng
    Sau đó dùng:return để trả về tổng điểm mới

"""

total_points = 100

def add_reward_points(current_points, points_earned):
    return current_points + points_earned

total_points = add_reward_points(total_points, 50)

print("Đã cộng thêm 50 điểm.")
print("Tổng điểm hiện tại của khách hàng:", total_points)